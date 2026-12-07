# 小学 → 初中衔接

把小学（外研社三起）与初中（人教版 2024）的语法点连在一起。

| 文件 | 内容 |
|---|---|
| `cross_stage_prerequisites.csv` | 初中语法点 → 所依赖的小学语法点，共 260 条（147 个初中点，142 个小学点） |
| `primary_to_junior_followons.csv` | 反向索引：小学语法点 → 后续出现的初中语法点 |
| `grammar_strands.csv` | 34 条贯通语法线（小学 22 条中 21 条延续到初中，另有 12 条初中新增；1 条仅在小学收口） |

先修编号均可在 `primary/data/grammar/all_grammar.csv` 与 `junior/data/grammar/all_grammar.csv` 中找到。九年级下册相关行带有待核对标记。
