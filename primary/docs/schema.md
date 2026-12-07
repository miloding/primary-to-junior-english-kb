# 字段说明

所有 CSV 均为 UTF-8（带 BOM），Excel 可直接打开。所有表末尾都有 `edition_status`：`正式本` 或 `早期版/待正式本核对`（仅六年级下册）。

## data/vocab/vocab_<册>.csv 与 all_vocab.csv

分册表（3A…6B）：

| 字段 | 含义 |
|---|---|
| word | 词或短语（按教材词表形式） |
| 中文 | 简要中文释义（为简要整理） |
| book / unit / unit_title | 册、单元、单元标题 |
| 词汇级别 | 黑体（课标二级必掌握，可考拼写）或非黑体（拓展 / 认读） |
| first_appearance | 词表首次列入的册与单元 |
| textbook_first_section | 课本中最早出现的板块（如 Get ready、Start up） |
| 备注 | 核对说明（已去掉页码和课文引文） |

跨册总表 `all_vocab.csv`：每个词去重后一行。

| 字段 | 含义 |
|---|---|
| type | 词表词 / 专有名词 / 剧本词(plays) / 指令语词(视为已见) / 专项表见过(未进词表) / 课文见过(未进词表) / 课标有但课文未出现 |
| first_book, first_unit, first_unit_title | 最早在哪册哪单元学到或见到 |
| 首次词表级别 | 首次出现时的级别 |
| order_key | 册与单元的先后序号（数字越小越早），用于比较先后 |
| listed_in(所有出现的册/单元) / bold_in(黑体所在册/单元) | 该词在各册词表的位置 |
| textbook_first_seen(课文中最早检出) | 程序在课文中检索到的最早册与单元（不含页码，可能早于词表单元） |
| status / status_cn / status_from | 出题身份：can_spell（已学可拼写）、seen_not_spelling（见过不考拼写）、unseen（超纲）及依据 |

## data/vocab/aux/

- `supplementary_words_<册>.csv`：专有名词（人名、地名）与剧本词。
- `instruction_words_<册>.csv`：只出现在活动指令或栏目名里的词（按维护者决定视为「已见」），含首次出现的单元与次数；已去掉指令原文。
- `unlisted_words_<册>.csv`：课文中出现、但本册词表未列的词及次数，`note` 里注明是否「后来列入词表」及何时。由 OCR 统计得到，单次出现的词可能是识别错误。

## data/grammar/

`grammar_<册>.csv` 与 `all_grammar.csv`：

| 字段 | 含义 |
|---|---|
| grammar_id | 如 4A-U1-1（册-单元-序号；W 表示 Welcome） |
| 语法点 / 核心句型 | 语法点名称与**句型框架**（用 + 号和中文占位符表示，不含课本例句原文） |
| 要求层级 | 核心 / 感知 / 复现，及少量细分 |
| 来源板块 | 该语法点依据课本哪个板块（In focus、Check it、Tip 等）确定 |
| 先修(prerequisite) | 本册内的先修语法点 ID |
| 出题提示 | 出题时的注意点 |
| 跨册先修 / 后续发展 | 仅总表：跨册先修与被哪些语法点引用 |

`grammar_strands.csv`：把 218 个语法点按「语法线」（如一般现在时、情态动词）串起来，列出每条线内的步骤、层级和分阶段出题提示；`grammar_strand_list.csv` 是 22 条语法线的概览。

## data/units/

`units_<册>.csv`、`all_units.csv`：册、单元、单元标题、语音目标（phonics）。

## data/curriculum/

- `coverage_505.csv`：义务教育英语课标二级 505 词在 8 册教材中的收录情况与出题身份。
- `policy_seen.csv`：课标有而教材词表未收的词，按维护者裁定的规则（课文或剧本首次出现的单元算见过，可读不考拼写）。
- `coverage_numbers_months.csv`：数词、月份、星期的出题身份。

## exercises/

3A、4A、5A、6A 每册目录含 `md/`（Markdown，YAML 头含元数据，含题目、答案解析表与词汇核验）、`pdf/`（A4 一页学生卷与教师答案）与 `index.json`（全部题目、选项、答案、语法点、解析）。3B 目前只有第 1 单元样卷的 `md/` 与 `pdf/`。
