# Литература по теме диссертации

Аннотированный список к записям в `bibtex_base.bib`: 61 источник, из них 54
выпущены в 2020 году или позже. Для каждого указано, о чём он и где пригодится в
тексте. Номера разделов даны по состоянию на декабрь 2026 года.

Выходные данные сверены с Crossref, arXiv и сайтами издателей. Описания
составлены по аннотациям, полные тексты статей не разбирались: перед
цитированием конкретных результатов их нужно прочитать.

## ПИД-регулирование и критерии сравнения

Для: гл. 1, раздел 1.1; гл. 4, раздел 4.1.

- **`Grimholt2018`** — Grimholt, Skogestad.
  [Optimal PI and PID control of first-order plus delay processes and evaluation of the original and improved SIMC rules](https://doi.org/10.1016/j.jprocont.2018.06.011).
  Journal of Process Control, 2018.

  *О чём.* Оптимальные настройки ПИ- и ПИД-регулятора для звена первого порядка
  с запаздыванием и проверка правил SIMC. Оптимальность понимается как минимум
  IAE (интеграла модуля ошибки) при заданной робастности.

  *Чем полезен.* Передаточная функция секции нагрева в гл. 2 именно такого вида.
  По этим правилам можно настроить обычный ПИД и сравнить с ним нейро-ПИД:
  сейчас сравнение идёт с одним набором коэффициентов, выбор которого не
  обоснован.

- **`Sarhadi2025`** — Sarhadi.
  [On the Standard Performance Criteria for Applied Control Design: PID, MPC or Machine Learning Controller?](https://arxiv.org/abs/2503.14379).
  arXiv, 2025.

  *О чём.* Предлагает стандартный набор критериев для проверки регуляторов, в
  том числе нейросетевых: качество слежения, затраты на управление, робастность.

  *Чем полезен.* Готовый перечень показателей для гл. 4, где сейчас приведено
  только перерегулирование.

- **`Astrom2026`** — Åström, Hägglund.
  [Advanced PID Control](https://doi.org/10.1002/9781394442102). Wiley, 2026.

  *О чём.* Классическая монография по ПИД-регулированию: настройка, подавление
  возмущений, робастность, связь с регуляторами на основе модели. Издание Wiley
  2026 года, первое издание вышло в ISA в 2006 году.

  *Чем полезен.* Академическая замена интернет-учебнику `PID_NIL_AP` (2008) в
  разделе 1.1.

- **`ISA_TR5_9`** —
  [ISA-TR5.9-2023, Proportional-Integral-Derivative (PID) Algorithms and Performance](https://www.isa.org/standard/isa-tr5-9).

  *О чём.* Технический отчёт ISA о формах ПИД-алгоритма, защите от интегрального
  насыщения, фильтрации и упреждении.

  *Чем полезен.* Отраслевой документ к разделам 1.1.1 и 1.1.3. В списке
  стандартов ISA-5 (раздел 3.2) он пока указан как работа рабочей группы, хотя
  вышел в 2023 году.

- **`Sundstrom2026`** — Sundström, Bauer, Guzmán et al.
  [A Practical Guide to PID Controller Implementation](https://arxiv.org/abs/2604.15918).
  arXiv, 2026.

  *О чём.* Эталонная реализация ПИД с псевдокодом: ограничения исполнительного
  механизма, шум, безударное переключение, переменный шаг.

  *Чем полезен.* Раздел 1.1.3 и программная реализация: что нужно добавить к
  формуле, чтобы регулятор работал на реальном клапане.

- **`Somefun2021`** — Somefun, Akingbade, Dahunsi.
  [The dilemma of PID tuning](https://doi.org/10.1016/j.arcontrol.2021.05.002).
  Annual Reviews in Control, 2021.

  *О чём.* Обзор методов настройки ПИД с делением на три группы.

  *Чем полезен.* Раздел 1.1.2: фраза о «нескольких методах настройки» сейчас без
  ссылки.

- **`Hagglund2024`** — Hägglund, Guzmán.
  [Give us PID controllers and we can control the world](https://doi.org/10.1016/j.ifacol.2024.08.018).
  IFAC-PapersOnLine, 2024.

  *О чём.* Почему ПИД остаётся основным промышленным регулятором и как он
  соотносится с управлением по прогнозирующей модели (MPC).

  *Чем полезен.* Введение и актуальность: свежая ссылка к тезису о преобладании
  ПИД-регуляторов.

## Нейроуправление и нейро-ПИД

Для: гл. 1, разделы 1.2–1.3; гл. 2, разделы 2.1.4–2.1.5.

- **`Lawrence2024`** — Lawrence, Damarla, Kim et al.
  [Machine learning for industrial sensing and control: A survey and practical perspective](https://doi.org/10.1016/j.conengprac.2024.105841).
  Control Engineering Practice, 2024.

  *О чём.* Обзор машинного обучения в непрерывных производствах: гибридные
  модели, виртуальные датчики, оптимизация и управление, требования
  промышленности.

  *Чем полезен.* Главный обзор для актуальности и раздела 1.3. Отдельно
  разобрано, как встраивать априорные знания в обучаемые модели.

- **`Almachi2025`** — Almachi, Vicente, Bone et al.
  [Implementation of a Neural Network for Adaptive PID Tuning in a High-Temperature Thermal System](https://doi.org/10.3390/en18123113).
  Energies, 2025.

  *О чём.* Нейросеть подстраивает ПИД печи 18 кВт. Опыт на реальной установке:
  перерегулирование снижено с 53 до 41 %, время установления на 20 %.

  *Чем полезен.* Ближайший аналог работы: тепловой объект, та же схема, есть
  натурный эксперимент. Нужен для сравнения в гл. 4.

- **`Gunther2020`** — Günther, Reichensdörfer, Pilarski et al.
  [Interpretable PID parameter tuning for control engineering using general dynamic neural networks: An extensive comparison](https://doi.org/10.1371/journal.pone.0243320).
  PLOS ONE, 2020.

  *О чём.* Нейро-ПИД на рекуррентной сети сравнивается с обычным ПИД на четырёх
  эталонных объектах, с шумом и возмущениями. Предложенные сетью параметры
  проверяются на устойчивость.

  *Чем полезен.* Образец методики сравнения и ответ на вопрос об устойчивости и
  интерпретируемости.

- **`RodriguezAbreo2021`** — Rodriguez-Abreo, Rodriguez-Resendiz, Fuentes-Silva
  et al.
  [Self-Tuning Neural Network PID With Dynamic Response Control](https://doi.org/10.1109/access.2021.3075452).
  IEEE Access, 2021.

  *О чём.* Сеть подбирает коэффициенты ПИД по желаемым перерегулированию,
  времени установления и статической ошибке. Обучающая выборка получена
  генетическим алгоритмом.

  *Чем полезен.* Раздел 1.3.4: современный пример схемы с самонастройкой и
  другого способа обучить настройщик.

- **`Zribi2026`** — Zribi, Taouil.
  [Adaptive reinforcement learning-based tuning of neural PID controllers for nonlinear systems](https://doi.org/10.1177/10775463251404852).
  Journal of Vibration and Control, 2026.

  *О чём.* Скорость обучения нейро-ПИД выбирает агент обучения с подкреплением.
  Проверено на модели химического реактора.

  *Чем полезен.* Прямое сопоставление с адаптивным шагом обучения из раздела
  1.2.5.

- **`Lawrence2022`** — Lawrence, Forbes, Loewen et al.
  [Deep reinforcement learning with shallow controllers: An experimental application to PID tuning](https://doi.org/10.1016/j.conengprac.2021.105046).
  Control Engineering Practice, 2022.

  *О чём.* ПИД-регулятор как обучаемая стратегия в обучении с подкреплением.
  Опыт на физической установке, закон управления остаётся реализуемым в ПЛК.

  *Чем полезен.* Раздел 1.3.3 и гл. 4: довод в пользу того, чтобы обучать
  параметры ПИД, а не заменять его сетью.

- **`Park2025`** — Park, Jung, Kim et al.
  [Reinforcement Learning for Process Control: Review and Benchmark Problems](https://doi.org/10.1007/s12555-024-0990-1).
  International Journal of Control, Automation and Systems, 2025.

  *О чём.* Обзор обучения с подкреплением для управления процессами, 14
  алгоритмов на шести эталонных задачах.

  *Чем полезен.* Раздел 1.3.3 (адаптивно-критическая схема), в котором сейчас
  нет ни одной ссылки.

- **`Lakhani2022`** — Lakhani, Chowdhury, Lu.
  [Stability-preserving automatic tuning of PID control with reinforcement learning](https://doi.org/10.20517/ces.2021.15).
  Complex Engineering Systems, 2022.

  *О чём.* Автонастройка ПИД с контролем устойчивости: при ухудшении качества
  управление возвращается к исходному регулятору. Проверка на объекте второго
  порядка с запаздыванием.

  *Чем полезен.* Гл. 2: условие запуска обучения и возврат к безопасным
  настройкам.

- **`Ito2025`** — Ito, Wasa.
  [Data-Driven Adaptive PID Control Based on Physics-Informed Neural Networks](https://arxiv.org/abs/2510.04591).
  arXiv, 2025.

  *О чём.* Коэффициенты ПИД оптимизируются через дифференцируемую нейросетевую
  модель объекта (PINN).

  *Чем полезен.* Раздел 2.1.5: современный вариант передачи ошибки управления
  через модель объекта. Препринт.

- **`FelixArredondo2026`** — Félix-Arredondo, Nieto-Gutiérrez, Astengo-Noguez et
  al.
  [Your PID Is Already a Neural Network: Learning Its Gains with Only Three Weights and No Teacher](https://arxiv.org/abs/2611.16050).
  arXiv, 2026.

  *О чём.* Показано, что дискретный ПИД точно представим рекуррентной сетью с
  тремя весами, которые совпадают с коэффициентами регулятора.

  *Чем полезен.* Раздел 1.3.4: развитие подхода Н. Джха, где веса выходного слоя
  тоже соответствуют коэффициентам ПИД. Препринт.

- **`Bonassi2022`** — Bonassi, Farina, Xie et al.
  [On Recurrent Neural Networks for learning-based control: Recent results and ideas for future developments](https://doi.org/10.1016/j.jprocont.2022.04.011).
  Journal of Process Control, 2022.

  *О чём.* Рекуррентные сети (NNARX, LSTM, GRU) как модели объекта для
  управления, условия их устойчивости.

  *Чем полезен.* Раздел 1.3.2: выбор архитектуры нейроэмулятора.

- **`Shprekher2022`** — Shprekher, Babokin, Zelenkov.
  [Neural Network Algorithm for Adjusting the PI Controller in the Shearer Control System](https://doi.org/10.17587/mau.23.13-22).
  Mekhatronika, Avtomatizatsiya, Upravlenie, 2022.

  *О чём.* Нейросетевая настройка ПИ-регулятора очистного комбайна: сеть
  распознаёт режим работы по кривой отклика. Журнал «Мехатроника, автоматизация,
  управление».

  *Чем полезен.* Пример нейросетевой настройки для промышленной машины из
  русскоязычного журнала.

- **`Golovko2017`** — Головко, Краснопрошин.
  [Нейросетевые технологии обработки данных. Учеб. пособие](https://elib.bsu.by/bitstream/123456789/193558/1/Golovko.pdf).
  БГУ, 2017.

  *О чём.* Учебное пособие по обычным и глубоким нейронным сетям.

  *Чем полезен.* Более новая книга того же автора, что и `Golovko_2001`, на
  которой построен раздел 1.2.

## Первоисточники нейроуправления

Для: гл. 1, разделы 1.2–1.3.

- **`Rumelhart1986`** — Rumelhart, Hinton, Williams.
  [Learning representations by back-propagating errors](https://doi.org/10.1038/323533a0).
  Nature, 1986.

  *О чём.* Статья, после которой алгоритм обратного распространения стал
  общепринятым.

  *Чем полезен.* Раздел 1.2.4: фраза «предложен в 1986 г.» сейчас без ссылки.

- **`NguyenWidrow1990`** — Nguyen, Widrow.
  [Neural networks for self-learning control systems](https://doi.org/10.1109/37.55119).
  IEEE Control Systems Magazine, 1990.

  *О чём.* Схема из двух сетей: эмулятор изучает объект, регулятор учится через
  эмулятор.

  *Чем полезен.* Раздел 1.3.2: первоисточник описанной там схемы.

- **`Narendra1990`** — Narendra, Parthasarathy.
  [Identification and control of dynamical systems using neural networks](https://doi.org/10.1109/72.80202).
  IEEE Transactions on Neural Networks, 1990.

  *О чём.* Идентификация и управление нелинейными объектами с помощью нейронных
  сетей, статическое и динамическое обратное распространение.

  *Чем полезен.* Раздел 1.3: базовая работа по нейроуправлению.

## Безопасность обучаемых регуляторов

Для: гл. 1, раздел 1.7; гл. 4.

- **`Brunke2022`** — Brunke, Greeff, Hall et al.
  [Safe Learning in Robotics: From Learning-Based Control to Safe Reinforcement Learning](https://doi.org/10.1146/annurev-control-042920-020211).
  Annual Review of Control, Robotics, and Autonomous Systems, 2022.

  *О чём.* Обзор безопасного обучения в управлении: от робастных регуляторов до
  формальной сертификации.

  *Чем полезен.* Помогает точно назвать, какие гарантии даёт предложенный
  регулятор, а какие нет.

- **`Phan2020`** — Phan, Grosu, Jansen et al.
  [Neural Simplex Architecture](https://doi.org/10.1007/978-3-030-55754-6_6).
  NASA Formal Methods, 2020.

  *О чём.* Neural Simplex: нейросетевой регулятор работает под надзором, при
  опасном управлении включается базовый регулятор, а сеть дообучается.

  *Чем полезен.* Готовая схема для связки «нейро-ПИД + обычный ПИД» и для
  ограничений, которые задаёт база знаний.

## Пастеризация молока как объект управления

Для: гл. 2.

- **`Indumathy2022`** — Indumathy, Sobana, Panda et al.
  [Modelling and control of plate heat exchanger with continuous high-temperature short time milk pasteurization process – A review](https://doi.org/10.1016/j.ceja.2022.100305).
  Chemical Engineering Journal Advances, 2022.

  *О чём.* Обзор моделей и регуляторов для пластинчатых пастеризаторов за 20
  лет, около 80 работ.

  *Чем полезен.* Главный источник для гл. 2: в ней сейчас нет обзора работ по
  управлению пастеризацией.

- **`Rasmussen2020`** — Rasmussen, Errico, Tronci.
  [Adaptive Feedback Control for a Pasteurization Process](https://doi.org/10.3390/pr8080930).
  Processes, 2020.

  *О чём.* Адаптивный ПИ-подобный регулятор пастеризации, параметры которого
  меняются вместе с состоянием процесса. Проверка на модели с возмущениями.

  *Чем полезен.* Прямой конкурент нейро-ПИД без нейросети. Сравнение с ним
  усилит гл. 4.

- **`Indumathy2020`** — Indumathy, Sobana, Panda.
  [Identification of high temperature short time milk pasteurization unit](https://doi.org/10.1111/jfpe.13410).
  Journal of Food Process Engineering, 2020.

  *О чём.* Идентификация модели пастеризатора по данным действующей установки
  (ARX, ARMAX, метод подпространств).

  *Чем полезен.* Раздел 2.1.3: как получить и проверить параметры модели на
  реальных данных.

- **`Huppertz2022`** — Huppertz, Nieuwenhuijse.
  [Constituent fouling during heat treatment of milk: A review](https://doi.org/10.1016/j.idairyj.2021.105236).
  International Dairy Journal, 2022.

  *О чём.* Обзор причин образования отложений при нагреве молока.

  *Чем полезен.* Раздел 2.1.2: обоснование дрейфа параметров секции нагрева,
  ради которого и нужна адаптация.

- **`Yilmaz2025`** — Yilmaz, Nguen, Chergui et al.
  [Predictive modeling for fouling and cleaning in heat exchangers during milk pasteurization](https://doi.org/10.1007/s00231-025-03589-x).
  Heat and Mass Transfer, 2025.

  *О чём.* Модель накопления и отмывки белковых и минеральных отложений,
  предварительно проверенная с промышленными партнёрами.

  *Чем полезен.* Позволяет задать в модели изменение объекта за смену и
  проверить на нём адаптацию.

- **`DairyHandbook`** —
  [Dairy Processing Handbook. Tetra Pak](https://dairyprocessinghandbook.tetrapak.com/).

  *О чём.* Действующая онлайн-версия справочника Tetra Pak.

  *Чем полезен.* Обновление к `TetraPak1995`.

## Нейро-символический ИИ

Для: введение; гл. 1, раздел 1.7; гл. 3, раздел 3.6.

- **`GarcezLamb2023`** — d'Avila Garcez, Lamb.
  [Neurosymbolic AI: the 3rd wave](https://doi.org/10.1007/s10462-023-10448-w).
  Artificial Intelligence Review, 2023.

  *О чём.* Программная статья о «третьей волне» ИИ: зачем и как соединять
  обучение и логический вывод.

  *Чем полезен.* Определение нейро-символического подхода. В тексте оно пока не
  дано, хотя вынесено в название работы.

- **`Hitzler2022`** — Hitzler, Eberhart, Ebrahimi et al.
  [Neuro-symbolic approaches in artificial intelligence](https://doi.org/10.1093/nsr/nwac035).
  National Science Review, 2022.

  *О чём.* Краткий путеводитель по направлениям нейро-символического ИИ.

  *Чем полезен.* Удобен для вводного абзаца в гл. 1.

- **`Bhuyan2024`** — Bhuyan, Ramdane-Cherif, Tomar et al.
  [Neuro-symbolic artificial intelligence: a survey](https://doi.org/10.1007/s00521-024-09960-z).
  Neural Computing and Applications, 2024.

  *О чём.* Обзор по представлению знаний, обучению, выводу и принятию решений.

  *Чем полезен.* Общая классификация методов. Уже использован в статье автора
  для OSTIS-2026.

- **`Colelough2025`** — Colelough, Regli.
  [Neuro-Symbolic AI in 2024: A Systematic Review](https://arxiv.org/abs/2501.05435).
  arXiv, 2025.

  *О чём.* Систематический обзор: отобрано 167 работ из 1428, показано, что
  объяснимости и доверию посвящено лишь 28 %.

  *Чем полезен.* Цифры для обоснования новизны. Препринт.

- **`Confalonieri2025`** — Confalonieri, Guizzardi.
  [On the multiple roles of ontologies in explanations for neuro-symbolic AI](https://doi.org/10.3233/nai-240754).
  Neurosymbolic Artificial Intelligence, 2025.

  *О чём.* Роли онтологий в объяснениях нейро-символических систем.

  *Чем полезен.* Обоснование того, зачем нейрорегулятору онтология (разделы 1.4
  и 3.4).

- **`Shilov2023`** — Шилов, Пономарев, Смирнов.
  [Анализ методов онтолого-ориентированного нейро-символического интеллекта при коллаборативной поддержке принятия решений](https://doi.org/10.15622/ia.22.3.4).
  Информатика и автоматизация, 2023.

  *О чём.* Обзор на русском языке: как онтология улучшает нейросетевую модель и
  как помогает объяснять её решения.

  *Чем полезен.* Терминология на русском и опора для раздела 1.4.

- **`Barbara2023`** — Barbara, Guarascio, Leone et al.
  [Neuro-Symbolic AI for Compliance Checking of Electrical Control Panels](https://doi.org/10.1017/s1471068423000170).
  Theory and Practice of Logic Programming, 2023.

  *О чём.* Проверка собранных электрошкафов на соответствие схеме: глубокое
  обучение и логическое программирование (ASP). Опыт на данных производителя.

  *Чем полезен.* Промышленный пример для раздела 3.6, близкий к теме: шкафы и
  электрические схемы.

- **`Siyaev2023`** — Siyaev, Valiev, Jo.
  [Interaction with Industrial Digital Twin Using Neuro-Symbolic Reasoning](https://doi.org/10.3390/s23031729).
  Sensors, 2023.

  *О чём.* Диалог с цифровым двойником на естественном языке через
  нейро-символический вывод.

  *Чем полезен.* Аналог идеи «живой» документации из раздела 3.5.

- **`Schmidt2026`** — Schmidt, Rincon-Yanez, Kharlamov et al.
  [LLMs on the Rise: Neuro-Symbolic AI for Knowledge Graph Construction in Manufacturing: Systematic Literature Review](https://doi.org/10.1109/access.2026.3665999).
  IEEE Access, 2026.

  *О чём.* Обзор построения графов знаний на производстве с помощью
  нейро-символических методов и языковых моделей.

  *Чем полезен.* Перспективы: автоматизация формализации стандартов и
  документации.

- **`Renkhoff2024`** — Renkhoff, Feng, Meier-Doernberg et al.
  [A Survey on Verification and Validation, Testing and Evaluations of Neurosymbolic Artificial Intelligence](https://doi.org/10.1109/tai.2024.3351798).
  IEEE Transactions on Artificial Intelligence, 2024.

  *О чём.* Обзор проверки и испытаний нейро-символических систем.

  *Чем полезен.* Как подтверждать достоверность гибридной системы.

- **`Acharya2024`** — Acharya, Raza, Dourado et al.
  [Neurosymbolic Reinforcement Learning and Planning: A Survey](https://doi.org/10.1109/tai.2023.3311428).
  IEEE Transactions on Artificial Intelligence, 2024.

  *О чём.* Обзор нейро-символического обучения с подкреплением и планирования.

  *Чем полезен.* Рецензируемая опора для разделов 3.6.2–3.6.3 о роботах и
  планировании.

## Онтологии, стандарты и OSTIS

Для: гл. 1, разделы 1.4–1.5; гл. 3.

- **`Vegetti2022`** — Vegetti, Henning.
  [Ontology network to support the integration of planning and scheduling activities in batch process industries](https://doi.org/10.1016/j.jii.2021.100254).
  Journal of Industrial Information Integration, 2022.

  *О чём.* Сеть онтологий для рецептурных производств, построенная на ISA-88 и
  ISA-95.

  *Чем полезен.* Ближайший аналог формализации ISA-88 из раздела 3.4. С этой
  работой нужно сравнить предложенный подход.

- **`Dombayci2017`** — Dombayci, Farreres, Rodríguez et al.
  [Improving automation standards via semantic modelling: Application to ISA88](https://doi.org/10.1016/j.isatra.2017.01.008).
  ISA Transactions, 2017.

  *О чём.* Полуавтоматическое построение онтологии по тексту ISA-88 и проверка
  стандарта на внутреннюю согласованность.

  *Чем полезен.* Второй прямой аналог для раздела 3.4, полезен и для критики
  самого стандарта.

- **`Sapel2025`** — Sapel, Molinas Comet, Dimitriadis et al.
  [A review and classification of manufacturing ontologies](https://doi.org/10.1007/s10845-024-02425-z).
  Journal of Intelligent Manufacturing, 2025.

  *О чём.* Обзор и классификация 65 производственных онтологий, рекомендации по
  повторному использованию.

  *Чем полезен.* Подтверждает или уточняет недостатки онтологий, перечисленные в
  разделе 1.5 без ссылок.

- **`Buchgeher2021`** — Buchgeher, Gabauer, Martinez-Gil et al.
  [Knowledge Graphs in Manufacturing and Production: A Systematic Literature Review](https://doi.org/10.1109/access.2021.3070395).
  IEEE Access, 2021.

  *О чём.* Систематический обзор графов знаний на производстве.

  *Чем полезен.* Раздел 3.1: рецензируемая опора к тезису об индустриальных
  графах знаний.

- **`Hogan2022`** — Hogan, Blomqvist, Cochez et al.
  [Knowledge Graphs](https://doi.org/10.1145/3447772). ACM Computing Surveys,
  2022.

  *О чём.* Подробное введение в графы знаний: модели, языки запросов, проверка,
  вывод.

  *Чем полезен.* Определения для раздела 1.4, в котором сейчас нет ссылок.

- **`Kocher2023`** — Köcher, Belyaev, Hermann et al.
  [A reference model for common understanding of capabilities and skills in manufacturing](https://doi.org/10.1515/auto-2022-0117).
  at - Automatisierungstechnik, 2023.

  *О чём.* Эталонная модель «возможностей и навыков» оборудования,
  подготовленная рабочей группой Plattform Industrie 4.0.

  *Чем полезен.* Раздел 3.5: с этой моделью можно сопоставить предложенную
  модель оборудования.

- **`Golenkov2023`** — Под ред. В. В. Голенкова.
  [Технология комплексной поддержки жизненного цикла семантически совместимых интеллектуальных компьютерных систем нового поколения](https://doi.org/10.35596/978-985-7267-25-5).
  Бестпринт, 2023.

  *О чём.* Монография с описанием действующей версии технологии OSTIS.

  *Чем полезен.* Базовый источник по OSTIS. Сейчас технология упоминается в
  тексте без ссылки на описание.

- **`Golenkov2026`** — Голенков, Гулякина, Шункевич.
  [Технологическая эволюция сообществ интероперабельных интеллектуальных систем](https://doi.org/10.35596/978-985-543-935-7).
  БГУИР, 2026.

  *О чём.* Новая монография об интероперабельных интеллектуальных системах.

  *Чем полезен.* Источник по интероперабельности: это понятие входит в третье
  положение, выносимое на защиту.

- **`Kovalev2023`** — Ковалёв.
  [Семантические модели и средства разработки искусственных нейронных сетей и их интеграции с базами знаний](https://doi.org/10.37661/1816-0301-2023-20-3-90-105).
  Информатика, 2023.

  *О чём.* Четыре уровня интеграции нейронных сетей в базы знаний OSTIS.

  *Чем полезен.* Позволяет точно указать, на каком уровне нейрорегулятор связан
  с базой знаний.

- **`ISA95_01_2025`** —
  [ANSI/ISA-95.00.01-2025 (IEC 62264-1 Mod), Enterprise-Control System Integration – Part 1: Models and Terminology](https://www.isa.org/standard/isa-95-00-01).

  *О чём.* Новая редакция первой части ISA-95, заменила редакцию 2010 года.

  *Чем полезен.* Обновить перечень в разделе 3.2.

- **`ISA_5_1_2024`** —
  [ANSI/ISA-5.1-2024, Instrumentation and Control Symbols and Identification](https://www.isa.org/standard/isa-5-1).

  *О чём.* Новая редакция ISA-5.1 с изменённым названием, заменила редакцию 2022
  года.

  *Чем полезен.* Обновить перечень в разделе 3.2.

- **`ISA_TR88_02_2022`** —
  [ISA-TR88.00.02-2022, Machine and Unit States: An implementation example of ISA-88.00.01](https://www.isa.org/standard/isa-tr88-00-02).

  *О чём.* Состояния машин и установок на основе ISA-88, заменил отчёт 2015
  года.

  *Чем полезен.* Обновить перечень в разделе 3.2.

## Развёртывание на ПЛК

Для: гл. 4, разделы 4.2–4.6.

- **`Doumanidis2023`** — Doumanidis, Rajput, Maniatakos.
  [ICSML: Industrial Control Systems ML Framework for native inference using IEC 61131-3 code](https://doi.org/10.1145/3592538.3594272).
  Proceedings of the 9th ACM Cyber-Physical System Security Workshop, 2023.

  *О чём.* Выполнение нейронных сетей прямо в ПЛК на языках IEC 61131-3,
  сравнение с TFLite.

  *Чем полезен.* Альтернатива портированию C++ на PLCnext, которую стоит
  обсудить в гл. 4.

- **`ZamoraArranz2026`** — Zamora-Arranz, Garcia-Bringas, Gude et al.
  [Leveraging programmable logic controllers for machine learning applications in industrial setups](https://doi.org/10.1016/j.rineng.2026.110194).
  Results in Engineering, 2026.

  *О чём.* Нейронная сеть и другие алгоритмы на Siemens S7-1516, замеры времени
  цикла, опыт на тепловом стенде.

  *Чем полезен.* Ориентир для замеров на AXC F 2152: в гл. 4 пока нет данных о
  времени выполнения.

- **`Sehr2021`** — Sehr, Lohstroh, Weber et al.
  [Programmable Logic Controllers in the Context of Industry 4.0](https://doi.org/10.1109/tii.2020.3007764).
  IEEE Transactions on Industrial Informatics, 2021.

  *О чём.* Критический обзор ПЛК и моделей программирования в Индустрии 4.0.

  *Чем полезен.* Раздел 4.3: обоснование выбора открытой платформы.

- **`IEC61131_3_2025`** —
  [IEC 61131-3:2025, Programmable controllers – Part 3: Programming languages](https://webstore.iec.ch/en/publication/68533).

  *О чём.* Четвёртая редакция стандарта языков программирования ПЛК.

  *Чем полезен.* Стандарт упоминается в гл. 3 и 4 без ссылки.

- **`Paleyes2023`** — Paleyes, Urma, Lawrence.
  [Challenges in Deploying Machine Learning: A Survey of Case Studies](https://doi.org/10.1145/3533378).
  ACM Computing Surveys, 2023.

  *О чём.* Обзор трудностей внедрения машинного обучения на реальных примерах.

  *Чем полезен.* Раздел 4.2: рецензируемое дополнение к книге А. Буркова.

## Обнаружение аномалий

Для: гл. 3, раздел 3.6.1.

- **`Filonov2016`** — Filonov, Lavrentyev, Vorontsov.
  [Multivariate Industrial Time Series with Cyber-Attack Simulation: Fault Detection Using an LSTM-based Predictive Data Model](https://arxiv.org/abs/1612.06676).
  arXiv, 2016.

  *О чём.* Обнаружение отказов по ошибке прогноза LSTM-сети на модели установки
  по переработке газойля.

  *Чем полезен.* Описывает тот же принцип, что и «предиктивный детектор» MLAD в
  разделе 3.6.1, где сейчас нет ссылок. Препринт.

- **`Darban2025`** — Zamanzadeh Darban, Webb, Pan et al.
  [Deep Learning for Time Series Anomaly Detection: A Survey](https://doi.org/10.1145/3691338).
  ACM Computing Surveys, 2025.

  *О чём.* Обзор глубокого обучения для поиска аномалий во временных рядах.

  *Чем полезен.* Место MLAD среди других методов.

## Журналы

Где следить за новыми работами и куда можно подать статью. Включение в перечень
ВАК Беларуси не проверялось, его нужно уточнить по действующему перечню.

| Журнал | ISSN | Тематика |
|---|---|---|
| Control Engineering Practice | 0967-0661 | промышленное применение методов управления |
| Journal of Process Control | 0959-1524 | управление технологическими процессами, настройка ПИД |
| ISA Transactions | 0019-0578 | автоматизация, стандарты ISA |
| IEEE Transactions on Industrial Informatics | 1551-3203 | ПЛК, промышленные сети, ИИ на производстве |
| Journal of Industrial Information Integration | 2452-414X | онтологии и интеграция данных предприятия |
| Neurosymbolic Artificial Intelligence | 2949-8732 | профильный журнал по нейро-символическому ИИ, открытый доступ |
| Applied Ontology | 1570-5838 | формальные онтологии |
| International Dairy Journal | 0958-6946 | технология переработки молока |
| Онтология проектирования | 2223-9537 | онтологии в инженерных задачах, на русском языке |
| Информатика (ОИПИ НАН Беларуси) | 1816-0301 | информатика и ИИ, Беларусь |
| Доклады БГУИР | 1729-7648 | информатика, автоматизация, работы по OSTIS |
| Open Semantic Technologies for Intelligent Systems | 2415-7740 | сборник конференции OSTIS |
