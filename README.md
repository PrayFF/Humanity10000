# HUMANITY 10000
**10,000 Questions About Our Future · 关于人类未来的一万个问题**

[Website](https://prayff.github.io/Humanity10000/) · [题库](https://prayff.github.io/Humanity10000/browse/?lang=zh) · [Discussions](https://github.com/PrayFF/Humanity10000/discussions) · [Source checks / 来源复核](https://prayff.github.io/Humanity10000/review/) · [Discussion guide / 讨论入口](https://prayff.github.io/Humanity10000/community/) · [Protocol](METHOD.md) · [Community](COMMUNITY.md)

Choose a question. Record your view before reading other posts, and share the evidence that could change it. The number in the name is a target. The live index shows actual coverage. The first 100 questions are the core. The next 900 investigate systems. Up to 9,000 more will address specific events after review of the first 1,000.

从你关心的问题开始。在看讨论前先写下判断，也写下可能改变看法的证据。项目名称代表目标，实际进度见首页。三层嵌套，核心 100 题，系统层增加 900 题，千题复核通过后再逐批增补 9,000 道细分题。公开投稿与独立实验隔离。欢迎在 Discussions 中按题号查找已有讨论、提交建议或反例。

## Build and review / 构建与审核

Python 3.11+ with the standard library. Run from the repository root.

```sh
python build.py
python check.py
python -m http.server 8012 --bind 127.0.0.1 --directory docs
```

Open [the local site](http://127.0.0.1:8012/). No database, build service, external font or API key is needed. The schematic globe is original. Run `python globe.py` only when redrawing it.

Edit the public records under `catalog/`. Pairs are ordered Chinese then English. Keep IDs, parent relations and published URLs stable. Link verified discussion numbers in `threads.json`. Review data provenance, rights, rendered layouts in both languages and all staged changes before a release. The static output under `docs/` is served by Pages from main. Changes require an explicit maintainer release. Keep private material out of issues, discussions, commits and history.

仅在 catalog 内编辑经审查的公开记录，中英文字段依次排列。新增必须有来源、判据、时间窗和父题。变更外部链接后核查实际落点，发布前执行构建与检查、复查暂存差异并验证手机与桌面显示。由维护者审核后发布 main 的 docs 目录。旧链接保留，实质改题另编号。

The dated file in `catalog/reviews-20261231.json` adds evidence checks without editing previously released questions. Each item links to its question by ID. Read its refs alongside the original question’s references. Record corrections in a dated batch, keep earlier records, update the build and validation scope, and test the review filters before publishing. Increment asset and index query versions together if the index format changes.

来源复核单独按日期存放，以编号关联原题。复核条目与原题书目合读。修订另建批次并保留旧记录，同步调整构建和检查范围。发布前核对复核筛选项，变更索引格式时同步更新资源与索引的缓存版本。

## Rights / 权利

No additional project license has been granted. The proposed choices for review are MIT for original code and CC BY 4.0 for original questions and explanatory text. Neither proposal is in effect. GitHub terms apply. References link to external works, which retain their own terms. Do not submit third-party text or data without permission.

项目尚未另行授予开源或内容许可。待审方案为原创代码 MIT、原创题库与说明 CC BY 4.0。两者均未生效。平台条款适用。外部作品按原站条款使用。
