#!/usr/bin/env python3
"""Re-wrap LaTeX prose lines to at most 80 characters (issue #43).

Usage:
    python scripts/format_text_80.py [--check] [--limit N] [FILES...]

With no FILES, formats all *.tex files in the current directory and under
tikz/ recursively. thesisby.cls and .bib files are deliberately out of
scope (see issue #43): the former is a third-party template, the latter
contain long URLs that must not be split.

Rules:
* Only lines longer than the limit are split; lines are never merged,
  so paragraph structure is preserved.
* Splitting happens only at spaces that lie outside protected spans.
* Protected spans stay on one line: inline math ($...$, $$...$$), and
  the argument groups of commands such as \\cite, \\ref, \\url, \\href,
  \\includegraphics.
* Lines inside math environments (equation, align, cases, ...), verbatim-
  like environments (verbatim, lstlisting, minted, comment), multi-line
  $$...$$ and \\[...\\] blocks, and lines containing an unescaped %
  comment are left untouched: formulas, listings and comments cannot be
  safely continued on the next line.
* A single unbreakable token longer than the limit (e.g. a long URL) is
  emitted on a line of its own.
* Line endings (CRLF/LF), leading indentation and a UTF-8 BOM are
  preserved.

--check formats in memory and exits with status 1 if any file would
change (useful for CI).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

DEFAULT_LIMIT = 80

_MATH_ENV_NAMES = (
    "equation", "equation*",
    "align", "align*",
    "alignat", "alignat*",
    "gather", "gather*",
    "multline", "multline*",
    "flalign", "flalign*",
    "eqnarray", "eqnarray*",
    "displaymath", "math",
    "cases", "dcases", "dcases*", "rcases",
)
_VERBATIM_ENV_NAMES = ("verbatim", "verbatim*", "Verbatim", "lstlisting", "minted", "comment")

_MATH_BEGIN = re.compile(r"\\begin\{(" + "|".join(re.escape(e) for e in _MATH_ENV_NAMES) + r")\}")
_MATH_END = re.compile(r"\\end\{(" + "|".join(re.escape(e) for e in _MATH_ENV_NAMES) + r")\}")
_VERB_BEGIN = re.compile(r"\\begin\{(" + "|".join(re.escape(e) for e in _VERBATIM_ENV_NAMES) + r")\}")
_VERB_END = re.compile(r"\\end\{(" + "|".join(re.escape(e) for e in _VERBATIM_ENV_NAMES) + r")\}")

# Commands whose [..]/{..} argument groups must not be split.
_ARG_CMD = re.compile(
    r"\\(?:cite|citep|citet|citealp|citeauthor|citeyear|ref|eqref|pageref|"
    r"autoref|url|href|includegraphics|input|include|verb)(?![A-Za-z])"
)
_COMMAND_NAME = re.compile(r"\\[A-Za-z]+")


def _find_group_end(text: str, open_pos: int) -> int:
    """Index just after the [..]/{..} group opened at open_pos, or -1."""
    open_ch = text[open_pos]
    close_ch = "]" if open_ch == "[" else "}"
    depth = 0
    i = open_pos
    n = len(text)
    while i < n:
        c = text[i]
        if c == "\\":
            i += 2
            continue
        if c == open_ch:
            depth += 1
        elif c == close_ch:
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return -1


def protected_spans(line: str) -> list[tuple[int, int]]:
    """Spans of the line that must not be split (inline math, command args)."""
    spans: list[tuple[int, int]] = []
    i, n = 0, len(line)
    while i < n:
        c = line[i]
        if c == "\\":
            m = _ARG_CMD.match(line, i)
            if m:
                end = m.end()
                if m.group(0) == r"\verb":
                    # \verb[d],<content>,d — content runs to the delimiter
                    j = end
                    while j < n and line[j] == " ":
                        j += 1
                    if j < n:
                        delim = line[j]
                        k = line.find(delim, j + 1)
                        end = n if k < 0 else k + 1
                else:
                    while end < n and line[end] in "[{":
                        j = _find_group_end(line, end)
                        if j < 0:
                            end = n  # unterminated group: protect to EOL
                            break
                        end = j
                spans.append((i, end))
                i = end
                continue
            m2 = _COMMAND_NAME.match(line, i)
            if m2:
                # plain command: skip its name; its {..} args hold prose
                # and stay wrappable (e.g. \textbf{...}).
                i = m2.end()
                continue
            i += 2  # escaped character (\%, \\, \$, \{, ...)
            continue
        if c == "$":
            j = i + 1
            while j < n:
                if line[j] == "\\":
                    j += 2
                    continue
                if line[j] == "$":
                    break
                j += 1
            if j < n:
                spans.append((i, j + 1))
                i = j + 1
                continue
        i += 1
    return spans


def _comment_start(line: str) -> int:
    """Index of the first unescaped '%' comment marker, or len(line)."""
    i, n = 0, len(line)
    while i < n:
        c = line[i]
        if c == "\\":
            i += 2
            continue
        if c == "%":
            return i
        i += 1
    return n


def _math_delim_tokens(content: str) -> list[str]:
    """Kinds of unescaped multi-line math delimiters, in order of appearance.

    '$' for $$, '[' for \\[ and ']' for \\].
    """
    toks: list[str] = []
    i, n = 0, len(content)
    while i < n:
        c = content[i]
        if c == "\\":
            if content.startswith(r"\[", i):
                toks.append("[")
            elif content.startswith(r"\]", i):
                toks.append("]")
            i += 2
            continue
        if content.startswith("$$", i):
            toks.append("$")
            i += 2
            continue
        i += 1
    return toks


def wrap_line(line: str, limit: int) -> list[str]:
    """Greedily wrap one line so every piece is at most `limit` chars."""
    if len(line) <= limit:
        return [line]

    indent_len = len(line) - len(line.lstrip(" \t"))
    indent = line[:indent_len]
    # trailing whitespace is dropped on rewritten lines: TeX collapses
    # end-of-line whitespace anyway, so this is rendering-neutral
    body = line[indent_len:].rstrip(" \t")
    if not body:
        return [line]

    spans = protected_spans(body)

    def in_span(pos: int) -> bool:
        return any(s <= pos < e for s, e in spans)

    breaks = [i for i, c in enumerate(body) if c in " \t" and not in_span(i)]
    if not breaks:
        return [indent + body]

    body_limit = max(limit - indent_len, 10)
    out: list[str] = []
    start = 0
    n = len(body)
    while start < n:
        if n - start <= body_limit:
            # remaining text fits entirely: emit it without breaking
            out.append(indent + body[start:])
            break
        fits = [b for b in breaks if start < b and b - start <= body_limit]
        if fits:
            best = fits[-1]
            out.append(indent + body[start:best])
            start = best + 1
        else:
            # first remaining token is longer than the limit: emit it alone
            nxt = next((b for b in breaks if b > start), None)
            if nxt is None:
                out.append(indent + body[start:])
                break
            out.append(indent + body[start:nxt])
            start = nxt + 1
    return out


def format_text(text: str, limit: int) -> str:
    """Wrap all eligible lines; returns the formatted text."""
    bom = ""
    if text.startswith("\ufeff"):
        bom, text = "\ufeff", text[1:]

    out: list[str] = []
    in_math_env = False
    in_verb = False
    in_dd = False   # inside a multi-line $$ ... $$ block
    in_br = False   # inside a multi-line \[ ... \] block

    for raw in text.splitlines(keepends=True):
        if raw.endswith("\r\n"):
            ending, content = "\r\n", raw[:-2]
        elif raw.endswith("\n"):
            ending, content = "\n", raw[:-1]
        else:
            ending, content = "", raw

        if in_verb:
            out.append(raw)
            if _VERB_END.search(content):
                in_verb = False
            continue
        if in_math_env:
            out.append(raw)
            if _MATH_END.search(content):
                in_math_env = False
            continue

        # Track multi-line $$ / \[ blocks on every line (delimiters inside
        # a trailing comment are ignored). Formulas stay on one line.
        cstart = _comment_start(content)
        dd, br = in_dd, in_br
        for kind in _math_delim_tokens(content[:cstart]):
            if kind == "$":
                dd = not dd
            elif kind == "[":
                br = not br
            else:
                br = False

        vb = _VERB_BEGIN.search(content)
        mb = _MATH_BEGIN.search(content)
        if vb and (not mb or vb.start() < mb.start()):
            out.append(raw)
            if not _VERB_END.search(content):
                in_verb = True
            continue
        if mb:
            out.append(raw)
            if not _MATH_END.search(content):
                in_math_env = True
            continue

        if (
            len(content) > limit
            and cstart == len(content)
            and not dd
            and not br
        ):
            wrapped = wrap_line(content, limit)
            for seg in wrapped:
                if not ending and seg is not wrapped[-1]:
                    seg += "\n"
                out.append(seg + ending)
        else:
            out.append(raw)

        in_dd, in_br = dd, br

    return bom + "".join(out)


def default_files() -> list[Path]:
    files = sorted(Path(".").glob("*.tex"))
    tikz = Path("tikz")
    if tikz.is_dir():
        files += sorted(tikz.rglob("*.tex"))
    return files


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("files", nargs="*", type=Path,
                        help="files to format (default: *.tex and tikz/**/*.tex)")
    parser.add_argument("--limit", type=int, default=DEFAULT_LIMIT,
                        help=f"maximum line length (default: {DEFAULT_LIMIT})")
    parser.add_argument("--check", action="store_true",
                        help="do not write; exit 1 if any file would change")
    args = parser.parse_args(argv)

    files = args.files or default_files()
    changed_total = 0
    for path in files:
        if not path.is_file():
            print(f"{path}: not found, skipped", file=sys.stderr)
            continue
        raw = path.read_bytes()
        text = raw.decode("utf-8")
        formatted = format_text(text, args.limit)
        if formatted == text:
            continue
        changed_total += 1
        if args.check:
            print(f"{path}: would change")
        else:
            path.write_bytes(formatted.encode("utf-8"))
            print(f"{path}: formatted")

    if args.check and changed_total:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())