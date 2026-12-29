<#
.SYNOPSIS
    Rebuild the dissertation PDF automatically when LaTeX sources change.

.DESCRIPTION
    Polls the project tree (every $IntervalSec seconds) for modification-time
    changes of LaTeX sources (*.tex, *.bib, *.cls, *.sty, glossary/bib style
    files) and everything under images/, skipping out/, .git/, .zed/, auto/
    and generated caches (_minted-*). When the changes settle, runs:

        latexmk -pdf -outdir=out -shell-escape main.tex

    Designed to be spawned as a Zed task ("Watch & build PDF", see
    .zed/tasks.json). Stop it with Ctrl+C in the task terminal.

.PARAMETER IntervalSec
    Polling interval in seconds (default 2).

.PARAMETER DryRun
    Detect changes but do not invoke latexmk (only prints the command).

.PARAMETER MaxRuntimeSec
    Exit automatically after this many seconds (0 = run forever).
    Handy for smoke-testing the watcher.

.EXAMPLE
    powershell -NoProfile -ExecutionPolicy Bypass -File scripts/watch_build.ps1

.EXAMPLE
    powershell -NoProfile -ExecutionPolicy Bypass -File scripts/watch_build.ps1 -DryRun -MaxRuntimeSec 15
#>

param(
    [int]$IntervalSec = 2,
    [switch]$DryRun,
    [int]$MaxRuntimeSec = 0
)

$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $root

$sourceExts = @('.tex', '.bib', '.cls', '.sty', '.gls', '.glo', '.glsdefs',
                '.ist', '.bbx', '.cbx', '.lbx')
$prunedDirs = @('.git', 'out', '.zed', 'auto')

function Test-PrunedDir {
    param([string]$Name)
    return ($prunedDirs -contains $Name) -or $Name.StartsWith('_minted')
}

function Get-RelativePath {
    param([string]$Path)
    return $Path.Substring($root.Length + 1)
}

function Get-SourceSnapshot {
    $snapshot = @{}
    $stack = [System.Collections.Stack]::new()
    $stack.Push($root)
    $imagesPrefix = (Join-Path $root 'images') + '\'
    while ($stack.Count -gt 0) {
        $dir = $stack.Pop()
        Get-ChildItem -LiteralPath $dir -Force -ErrorAction SilentlyContinue | ForEach-Object {
            if ($_.PSIsContainer) {
                if (-not (Test-PrunedDir $_.Name)) { $stack.Push($_.FullName) }
            }
            elseif ($sourceExts -contains $_.Extension.ToLower() -or
                    $_.FullName.StartsWith($imagesPrefix)) {
                $snapshot[$_.FullName] = $_.LastWriteTimeUtc
            }
        }
    }
    return $snapshot
}

function Compare-Snapshots {
    param([hashtable]$Old, [hashtable]$New)
    $diff = @()
    foreach ($key in $New.Keys) {
        if (-not $Old.ContainsKey($key) -or $Old[$key] -ne $New[$key]) {
            $diff += Get-RelativePath $key
        }
    }
    foreach ($key in $Old.Keys) {
        if (-not $New.ContainsKey($key)) {
            $diff += Get-RelativePath $key
        }
    }
    return $diff
}

if (-not $DryRun -and -not (Get-Command latexmk -ErrorAction SilentlyContinue)) {
    Write-Warning 'latexmk not found in PATH - rebuilds will fail until TeX Live is available.'
}

$last = Get-SourceSnapshot
Write-Host "[watch] Project root : $root"
Write-Host "[watch] Watching $($last.Count) files every ${IntervalSec}s (Ctrl+C to stop)"
if ($DryRun) { Write-Host '[watch] Dry-run mode: latexmk will not be invoked' }

$pending  = $false
$deadline = if ($MaxRuntimeSec -gt 0) { (Get-Date).AddSeconds($MaxRuntimeSec) } else { $null }

while ($true) {
    Start-Sleep -Seconds $IntervalSec
    if ($deadline -and (Get-Date) -ge $deadline) {
        Write-Host '[watch] Max runtime reached - exiting'
        break
    }

    $current = Get-SourceSnapshot
    $changed = @(Compare-Snapshots $last $current)

    if ($changed.Count -gt 0) {
        Write-Host ("[watch] Change detected: " + ($changed -join ', '))
        $pending = $true
        $last = $current
        continue
    }

    if (-not $pending) { continue }

    # No further changes since the previous poll: the edits have settled.
    $pending = $false
    if ($DryRun) {
        Write-Host '[watch] Would run: latexmk -pdf -outdir=out -shell-escape main.tex'
    }
    else {
        Write-Host '[watch] Rebuilding PDF ...'
        latexmk -pdf -outdir=out -shell-escape main.tex
        Write-Host "[watch] latexmk finished with exit code $LASTEXITCODE"
    }

    # If sources changed while the build was running, rebuild once more.
    $postBuild = Get-SourceSnapshot
    $duringBuild = @(Compare-Snapshots $current $postBuild)
    if ($duringBuild.Count -gt 0) {
        Write-Host '[watch] Sources changed during the build - will rebuild again'
        $pending = $true
    }
    $last = $postBuild
}