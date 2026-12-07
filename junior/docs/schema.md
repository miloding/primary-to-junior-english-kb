# 字段说明（初中）

所有 CSV 均为 UTF-8（带 BOM）。各表末尾有 `edition_status`：`正式本` 或 `待核对(非官方扫描件)`（仅九年级下册）。

## data/vocab/

分册表 `vocab_<册>.csv`：词或短语、词性、中文释义（简要整理）、是否黑体、课标级别、是否已在小学学过、出题身份（`exam_status`）等。不含音标、页码和课文原行。`forms_note` 仅保留括号内的异体或复数提示（如 `(= center)`、`(pl. teeth)`）。

跨册总表 `all_vocab.csv`：一词一行，含 `type`（词表词 / 书后小学词汇 / 专有名词 / 指令语词 等）、`data_status`（`ok` 或 `draft_scan` / `draft_scan|doubt`）。

`aux/`：专有名词与活动指令词（已去掉指令原文）。

## data/grammar/

`grammar_<册>.csv` 与 `all_grammar.csv`：`grammar_id`（如 8A-U1-1）、语法点、核心句型框架、要求层级、来源板块、先修（可含小学 grammar_id）、出题提示、附录索引、语法线、来源状态（`native_text` 或 `ocr_draft`）。不含课本例句和页码。

## data/units/

册、单元、标题、词条统计、目录语法/语音/词汇主题标签（不是课文原文）。

## data/appendices/

不规则动词、书后小学词汇清单、数词月份星期、语音规则索引（含音素标签，不含例词）、各单元语音重点、语法附录节标题索引（不含附录例句）。

## exercises/7A/

13 份测试：`md/`、`pdf/`（学生卷 + 教师答案）、`index.json`。每份 40 题。
