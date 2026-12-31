# Public release review / 公开发布检查

## Detail batch v0.3 and source review · 2026-12-31

[中文来源复核](https://prayff.github.io/Humanity10000/review/?lang=zh) · [Source checks](https://prayff.github.io/Humanity10000/review/?lang=en) · [Discussion pilots](https://prayff.github.io/Humanity10000/community/)

The 32 new drafts, H10K-01043 through H10K-01074, bring the public catalog to 1,074. It contains 816 binary, 149 numeric, 108 qualitative and one categorical question. The detailed layer has 74 of 9,000 entries. Earlier question records and permanent links remain intact. The 8,926 future entries are unfilled.

本次为 94 题另记来源复核说明，包括 56 道系统题和 38 道细分题。其中 75 道观察期止于 2027 或 2028 年，另有 19 道共用相关欧洲统计表。复核按问题判据逐项进行，依据已有表、技术说明或制度文本。55 个不同书目链接可能共享原始资料，不能视为 55 个独立证据。尚有 832 道系统题既无单独背景书目也未纳入本批。核实当前字段不保证未来发布，也不代表已知预测结果。

|Current source fit / 当前资料|Count / 数量|Meaning / 含义|
|---|---:|---|
|[Fields match · 字段匹配](https://prayff.github.io/Humanity10000/browse/?review=matched)|51|Existing fields support the test. 结果须用未来资料复核。|
|[Partial fit · 部分核实](https://prayff.github.io/Humanity10000/browse/?review=partial)|38|Check availability, exact definitions, joins or coverage. 仍需核对口径、配对或覆盖。|
|[Evidence gap · 资料缺口](https://prayff.github.io/Humanity10000/browse/?review=gap)|5|A combined measure or incompatible age band prevents direct resolution. 不得用邻近组或合并项强行判定。|

The five gaps concern text generation alone (0153), R&D alone (0157), purchases of ready-made software (0158) and two missing age bands (0235, 0236). The [Eurostat migration note, Annex I, p. 6](https://ec.europa.eu/eurostat/databrowser-backend/api/public/explanatory-notes/get/Info_note_ISOC_ENT_20261215.pdf#page=6) maps the archived enterprise dataset to multiple tables. The [part-time reasons table](https://ec.europa.eu/eurostat/databrowser/view/lfsa_epgar/default/table) reports percentages. Headcounts require comparable population totals and a rounding check. See each question for bilingual limitations, edition, publisher, title and locator. Some dynamic tables and document previews support only partial verification.

本次新增 33,840 对比较，累计 576,201 对。中英文标题与判据分别归一化后均无精确重复。中文标题或判据双字组、英文标题去停用词后的词集，三者任一 Dice 系数达到 0.55 即复核。三对都约 0.556，判定对象见下表。相似度不能排除所有语义重叠或共同冲击。

|IDs|Different outcomes / 区分|
|---|---|
|01054 / 0434|Master’s pay and unemployment vs associate unemployment · 硕士薪酬与就业双判据、副学士失业率|
|01057 / 0595|Within-year approval date vs country of first approval · 年内批准时间、首次批准地|
|01061 / 0670|Convergence in electric market shares vs unit sales growth · 车型电动化率收敛、销量增量|

This release adds original writing, source metadata and links, scripts and generated static pages. Third-party tables, copies of papers, account information and experimental submissions are excluded. No additional license has been adopted. Coverage checks include allowed paths, common secret patterns, local links, question IDs, search index, source notes, discussion links and sitemap. Browser regression covers language switching, small screens, filters, paging, sharing and direct navigation. Checks do not certify every external link or validate every interpretation.

本次新增内容限原创题目、译文、审核说明、书目定位、代码及静态页面。外部资料各自适用原站条款。未复制数据集或研究原件。讨论页链接四个试点及十领域和研究方法标签。标签用于检索，GitHub 原生分类保持原状。

## Core v1.0 · 2026-12-30

100 original Chinese questions with editorial English translations. Ten per field. 62 binary tests, 8 numeric outcomes and 30 unscored qualitative inquiries in 44 topic groups. All 100 have bilingual rationale, time windows, rules and resolution locators. There are 21 without separate background references. For question 61 the sample list needs verification before any public resolution.

100 道核心题，中英文标题按大小写、空格和标点归一后均无重复。题 1 与 2 分别要求六域全达标、九类中多数超越；52 与 60 分别审查衰老干预和健康寿命；81 的载人任务不与无人探测混计。同行可按编号提出更多语义重叠。44 个主题组不能视为 100 个独立事件。

### Scope

- The release contains original research questions, editorial tests, bibliographic pointers, original software and schematic artwork. External sources retain their rights. No external datasets, third-party articles, copyrighted images or account records are included. No license selected.
- 本站仅含原创题目、判定说明、书目和出处、原创程序及示意图。不含实验作答或私有历史。无第三方脚本、外部字体、访客跟踪或提交后端。第三方材料仅作链接和定位。代码和内容许可分别待确认。
- The checker validates allowed paths, common credential patterns, local links, language fields, unique IDs, search pages and sitemap coverage. It does not establish future availability, completeness of public records or semantic equivalence of every translation. See the protocol for missing evidence.
- 本地浏览器测试覆盖双语、手机布局、火星检索、分页、多条件筛选、清空与复制链接。自动检查不能替代逐项领域复核。未对全部外部网页作可用性保证。

## Systems v0.9 · 2026-12-30

The 900 new research drafts complete a nested index of 1,000 questions. Each core question has at least one child. The first three extensions examine world population, Singapore’s resident composition and the functions of money in Germany. The study design separates changes in population shares from claims about resource allocation. It separates payment instruments from money itself.

千题合计 768 道二元、125 道数值、106 道定性、1 道多分类。三个优先方向见 [0101](https://prayff.github.io/Humanity10000/q/H1K-0101/)、[0102](https://prayff.github.io/Humanity10000/q/H1K-0102/)、[0103](https://prayff.github.io/Humanity10000/q/H1K-0103/)。以新加坡全体居民作为本地口径，不同国家的族群类别不合并。德国支付调查缺少非货币交换的完整分母，因此保留定性研究。

### Duplicate review

Both languages have unique normalized titles and tests. We screened all 499,500 pairs using Dice similarity of Chinese title bigrams, English title word sets without common function words and Chinese test bigrams. A value of at least 0.60 on any measure flagged nine pairs. A separate reading caught two collisions before release that a string test alone could miss. The replacement questions examine food preparation versus housework and pension coverage growth.

近似题对复核如下。共同数据源和同一技术任务的子题需要按组分析。

|IDs|区分 / Distinct outcomes|
|---|---|
|0560 / 0581|不同死因的性别差距 · Different causes of death|
|0481 / 0485|独立与勤奋、想象与服从 · Different value contrasts|
|0160 / 0301|数据约束与融资障碍 · Data vs finance|
|0404 / 0560|幼儿发展与死亡 · Development vs mortality|
|0262 / 0299|劳动份额与保障覆盖 · Labor share vs protection|
|0889 / 0891|单人乘车与异常停驶 · Occupancy vs stoppages|
|0185 / 0190|青年用途与家庭构成 · Youth use vs household mix|
|0131 / 0192|重要模型与论文 · Models vs articles|
|0183 / 0645|AI 使用与住房支出 · AI adoption vs housing costs|

### Evidence limits

The extension uses 112 distinct primary lookup URLs for groups of questions. These are source locators, not 112 independent confirmations. Twelve extensions include an explicit background citation. Other extensions remain at lead grade C with a proposed resolution source. Some series may be discontinued, revised or unavailable at the required level of detail. Cross-check vintage, exact field, interpretation and denominator before preregistration. The review covers editorial structure, overlap, attribution and release safety. It does not certify data availability or authorize reuse of third-party materials.

扩展题覆盖 2027 至 2036 年，共用同源资料的题目按关联事件分析。原始机构入口、作者自拟判据与实际结局应分开。自动筛查不能排除全部语义重复。除非另有约定，观察期始于 2027 年初，判定截止为终年后第三年末，历史基线可早于观察期。未指定未来出版日的入口视为滚动更新。

## Detail pilot v0.1 · 2026-12-30

12 child questions bring the total to 1,012. The pilot tests demographic momentum, age-adjusted resident composition and payment behavior. It adds seven binary, three numeric and two qualitative questions. All have a parent, public source and review date. No exact duplicate titles or tests in either language. The closest matches include population growth versus new electricity connections in sub-Saharan Africa, and age-specific composition versus overall share in Singapore. They measure different outcomes. The payment lower bound is a mathematical bound on overlap, not a cross-tabulated survey result.

12 道细分题指向三个重点系统题。全库共 775 道二元、128 道数值、108 道定性和 1 道多分类。细分题中区域人口增量与新增通电人口、年龄层差异与全体居民占比各为不同结果，相关题目不能当作独立证据。涉及德国现金的边际比例不能还原个人选择。判定前仍需复查资料、抽样框与版本。尚有 8,988 道细分题待建设。

## Detail batch v0.2 · 2026-12-30

This batch adds three questions per field, 30 in total. The catalog now contains 1,042 questions (797 binary, 136 numeric, 108 qualitative and one categorical). There are 8,958 places left in the detailed collection. The additions filter isolates each expansion. Four core discussions are open. The earlier counts above describe their individual releases.

本批 30 题按领域各 3 题，合计 42 道细分研究稿。可在题库选择“仅显示本层新增”。早期批次数量为版本快照。新增题均列原机构及主判定入口，未来统计和独立背景资料仍需核查。注意欧盟小企业总体采用率与成员国间离散度、公转周期组别差异与总体质量测量覆盖、副学士薪酬位置与本科学历溢价有不同的判定对象。所有问题的中英文归一标题和判据分别无精确重复。
