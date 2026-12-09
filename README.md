# 小学到初中英语知识库

**primary-to-junior-english-kb** · 署名：吉娜教育 / Milo Ding

把中国小学到初中的英语教材，整理成**可检索、可计算的结构化数据**：每个词最早在哪一册哪一单元学到，每个单元有哪些语法点、属于核心还是感知、依赖哪些先修语法，并配套原创练习和出题用词自检工具。

> **本仓库不含教材原文、课本扫描件、页图或原版音频。** 教材著作权归相应出版社所有，详见 [`NOTICE.md`](NOTICE.md)。

> **配套语文资料**：小学一至六年级十二册的识字、写字、词语、纵向进阶、背诵索引与语文园地研究，见同一维护者的[小学语文识字与写字知识库](https://github.com/miloding/primary-chinese-kb)。

## 特色：小学 → 初中的语法衔接

小学与初中的语法点放在同一套编号与「先修」关系里，可以回答：某个初中语法点要先学过小学哪几课？一个小学语法点后面在初中怎样加深？一个孩子学到某册某单元，下一句话里有没有他还没学过的词？

跨学段先修与贯通语法线见 [`bridge/`](bridge/)。

## 目录与进度

| 目录 | 内容 | 状态 |
|---|---|---|
| [`primary/`](primary/) | 小学：外研社《英语》（三年级起点，2024 新版）三上到六下 | 已公开；六下为**早期版，待正式本核对** |
| [`junior/`](junior/) | 初中：人教版《英语》（2024 年版）七上到九下 | **已整理，待维护者确认后公开**；九下为**待核对（非官方扫描件）** |
| [`bridge/`](bridge/) | 小学→初中语法先修、反向索引与贯通语法线 | 随初中部分一并公开 |

```
primary-to-junior-english-kb/
├─ primary/    小学（data / exercises / scripts / docs）
├─ junior/     初中（data / exercises / scripts / docs）
├─ bridge/     跨学段衔接
├─ NOTICE.md   版权与来源说明
├─ LICENSE     脚本：MIT
└─ LICENSE-DATA 数据、练习与文档：CC BY-NC-SA 4.0
```

详细说明见 [`primary/README.md`](primary/README.md)、[`junior/README.md`](junior/README.md)。

## 快速开始

```bash
# 小学进度
python3 primary/scripts/check_learned.py 4A-U3 "We can go out to play in sunny weather."
# 初中进度（默认叠加小学词表）
python3 junior/scripts/check_learned.py 8A-U1 "During the holiday, I went to the beach."
```

数据是 UTF-8 CSV，Excel 与 pandas 可直接读取。

## 版权声明

- 小学教材著作权归外语教学与研究出版社；初中教材著作权归人民教育出版社。本仓库**不提供**课文、插图、音频、版式或扫描件，也不构成授权转载。
- 部分练习题情境句为配合教材单元的少量引用，仅供教学研究，详见 [`NOTICE.md`](NOTICE.md)；权利人如有异议，可通过 GitHub Issues 提出，我们将删除相关内容。
- 许可证：脚本为 **MIT**（[`LICENSE`](LICENSE)）；数据、练习题与文档为 **CC BY-NC-SA 4.0**（[`LICENSE-DATA`](LICENSE-DATA)）。

## 署名方式

> 吉娜教育 / Milo Ding：小学到初中英语知识库，https://github.com/miloding/primary-to-junior-english-kb

## 相关知识库

- **小学语文识字与写字知识库**：[https://github.com/miloding/primary-chinese-kb](https://github.com/miloding/primary-chinese-kb)
  - 内容：十二册识字表、写字表和词语表，本课音义与推荐组词、纵向进阶、背诵索引及语文园地研究。
  - 两个仓库由 **吉娜教育 / Milo Ding** 维护，分别提供英语与语文资料；使用时请同时查看各自的版本状态、质量说明和许可证。

## 维护者

吉娜教育 / Milo Ding（GitHub: [miloding](https://github.com/miloding)）
