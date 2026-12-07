# 小学到初中英语知识库

**primary-to-junior-english-kb** · 署名：吉娜教育 / Milo Ding

把中国小学到初中的英语教材，整理成**可检索、可计算的结构化数据**：每个词最早在哪一册哪一单元学到，每个单元有哪些语法点、属于核心还是感知、依赖哪些先修语法，并配套原创练习和出题用词自检工具。

> **本仓库不含教材原文、课本扫描件、页图或原版音频。** 教材著作权归出版社所有，详见 [`NOTICE.md`](NOTICE.md)。

## 特色：小学 → 初中的语法衔接

大多数教材资料库只整理单册。本项目把语法点放进**同一套编号与「先修」关系**里，目标是回答这类问题：

- 初中的某个语法点（比如现在完成时），要先学过小学哪几个语法点？
- 一个小学语法点，后面在哪些年级反复出现、怎样加深？
- 一个孩子学到某册某单元，下一句话里有没有他还没学过的词？

小学部分内部已经建立了跨册的先修与「语法线」（共 218 个语法点、22 条语法线，三年级到六年级贯通）。初中部分整理时，已把初中语法点挂接到小学语法点上，并把语法线延伸到初中；这部分将随初中数据一起补入，公开前还会核对。

## 目录与进度

| 目录 | 内容 | 状态 |
|---|---|---|
| [`primary/`](primary/) | 小学：外研社《英语》（三年级起点，2024 新版）三上到六下，词表 1414 条、语法点 218 个、原创语法练习 | 已整理；六下为**早期版，待正式本核对** |
| [`junior/`](junior/) | 初中英语 | **整理中**，审核完成后补入 |

```
primary-to-junior-english-kb/
├─ primary/    小学（data/ 数据，exercises/ 原创练习，scripts/ 工具，docs/ 字段说明）
├─ junior/     初中（整理中）
├─ NOTICE.md   版权与来源说明
├─ LICENSE     脚本：MIT
└─ LICENSE-DATA 数据、练习与文档：CC BY-NC-SA 4.0
```

小学部分的详细说明、覆盖范围表、快速使用方法见 [`primary/README.md`](primary/README.md)。

## 快速开始

```bash
# 检查一句话对学到某个进度的孩子是否超纲（小学）
python3 primary/scripts/check_learned.py 4A-U3 "We can go out to play in sunny weather."
```

数据是 UTF-8 CSV，Excel 与 pandas 可直接读取。

## 版权声明

- 教材（课文、插图、音频、版式、扫描件）的著作权归相应出版社所有，本仓库**不提供**这些内容，也不构成授权转载。
- 小学部分题目情境句中有少量配合教材单元的引用，仅供教学研究，详见 [`NOTICE.md`](NOTICE.md)；权利人如有异议，可通过 GitHub Issues 提出，我们将删除相关内容。
- 许可证：脚本为 **MIT**（[`LICENSE`](LICENSE)）；数据、练习题与文档为 **CC BY-NC-SA 4.0**（[`LICENSE-DATA`](LICENSE-DATA)），可在署名、非商业用途、相同方式共享的前提下使用与修改。

## 署名方式

> 吉娜教育 / Milo Ding：小学到初中英语知识库，https://github.com/miloding/primary-to-junior-english-kb

## 数据质量说明

词表与语法点由维护者依据课本整理，整理过程使用了 OCR 与 AI 辅助，并经多轮核对；仍可能存在遗漏或个别判断不当，欢迎在 Issues 里指正。中文释义为简要整理。

## 维护者

吉娜教育 / Milo Ding（GitHub: [miloding](https://github.com/miloding)）
