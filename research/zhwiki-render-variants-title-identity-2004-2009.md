# 中文维基百科：简繁转换、显示标题与页面身份（2004—2009）

> 2026-12-28；artifact-backed mechanism study，非 M1 完整案例、非 M3 实测。
> 基线 main: 2e39deda94b8ef955035e9087a045a0e6ff2f6db。研究单位：zh.wikipedia.org 的 MediaWiki 简繁及地区词汇转换层，不是所有中文维基项目或所有条目。

## 1. 覆盖缺口

查阅完整目录树（355 项）、AGENTS、README、ROADMAP、RESEARCH_PLAN、METHOD、PRIOR_ART、sites.csv 和最近五次提交；#23 CLDP 与 #24 无名小站均已合并，最新提交补入校内/人人域名迁移；开放 PR 查询为空。目录未见中文维基专题；默认分支检索“维基百科”“MediaWiki”未返回结果（代码索引可能漏检，PRIOR_ART 已提及 WikiTeam）。已有 Netscape/Discuz/CLDP 编码专题，本研究新增的是 Unicode 文本解码之后、服务器端渲染之前的文字变体层及标题身份，不重做通用字符集史。

M0 的 schema、fixture、站点表头虽已存在，独立编目仍未验收；M1/M2/M3 仍有缺口。本笔记提供 M2 的一个平台时点切片及 M3 的输入控制条件，不把 Wiki 硬塞入博客/SNS 三案例。

## 2. 证据索引（均于 2026-12-28 阅读）

| ID | 等级 / 家族 | 文献或 artifact 与定位 | 支持范围 |
|---|---|---|---|
| E1 | A / MediaWiki 开发 | [SVN r5243](https://static-codereview.wikimedia.org/MediaWiki/5243.html)，2004-09-16 20:18（档案未显示时区），LanguageZh.php diff 新版 3–12、31–101 行 | 实际打开的历史源代码差异；UTF-8 语言类、浏览器语言首选、字词替换及手工标记的早期实现 |
| E2 | A / MediaWiki 发行（与 E1 属同一开发家族） | [MediaWiki 1.4beta1 公告](https://lists.wikimedia.org/hyperkitty/list/mediawiki-announce@lists.wikimedia.org/2004/12/)，2004-12-03，标题及 New features 段 | beta 已公告简繁转换支持；不是中文站生产部署日期；未验证签名 |
| E3 | A / 中文维基用户讨论 | [Wikipedia-l 2004-06-16](https://lists.wikimedia.org/hyperkitty/list/wikipedia-l@lists.wikimedia.org/message/JIWXWTDEJ3NSHOK6J2EEZNJLFYVD27IS/)，正文及所引 6 月 15 日来信 | 当时已有合并编辑与分站争议；自动转换仍被回复者视为目标；不将参与者规模判断当统计 |
| E4 | A / MediaWiki 开发（同 E1） | [Wikitech-l 2005-04-12](https://lists.wikimedia.org/hyperkitty/list/wikitech-l@lists.wikimedia.org/message/G4KB5OKORMIGOACFMIFWASVAC2EHJPPF/)，回答第一个问题 | 开发者描述自动标题转换、T 标记及跨变体内部链接解析 |
| E5 | A / MediaWiki 开发（同 E1） | Feng 与 Dantchih，[Chinese conversion the wiki way](https://meta.wikimedia.org/wiki/Wikimania05/Paper-ZZ1)，Wikimania 2005 论文集，Automatic conversion、Initial conversion tables、Customizable conversion tables、Manual conversion、Deployment status 各节 | 渲染时转换、混写原文、表及人工标记；作者报告 1.4 升级后部署；不是独立验证生产规模 |
| E6 | B / 独立研究 | Han-Teng Liao, Conflict and Consensus in the Chinese Version of Wikipedia, IEEE Technology and Society Magazine 28(2), 2009, pp.49–56, [DOI](https://doi.org/10.1109/MTS.2009.932799)；[可读作者上传文本](https://www.researchgate.net/publication/224504395_Conflict_and_consensus_in_the_Chinese_version_of_Wikipedia)，pp.51–52 Unicode-Based Automatic Conversion / User-Generated Mapping | 回顾 2004 起的转换及地区词汇扩展；不用于确定精确上线日期。作者上传时间与 2009 发表时间分开 |
| E7 | A（2007 年当事者观点）/ C 性质（对早期的回顾） / 用户博客 | [Transcription: How Chinese Wikipedia fell into disarray](https://blog.yhuang.org/?p=55)，2007-02-02，正文前数段 | 对字形与地区词汇转换混用的批评，显示体验评价不同于开发者总体反馈；不代表全体用户；页面有后加 Edit 段，不将其内容自动归入 2007 |
| E8 | C / 后出项目说明 | [Automatic conversion between simplified and traditional Chinese](https://meta.wikimedia.org/wiki/Automatic_conversion_between_simplified_and_traditional_Chinese/en)，导言称 2004-12-23 起运行；当前页可读但版本形成时间未核定 | 精确部署日线索，暂不升为 A；不能把后来文档的全部变体选项回填 2004 |
| E9 | 当前档案目录观察 / 开发家族 | [Wikimedia 1.4 release index](https://releases.wikimedia.org/mediawiki/1.4/)，beta1、beta3、beta4、1.4.0 条目 | 可定位发行包；目录时间不是历史站点 capture；未下载包 |

E1/E2/E4/E5/E9 不因不同 URL 而增加独立来源数。E3 是使用者/社区争议记录；E6 是独立作者的分析，但其历史叙述可能引用项目资料，不能把它当作第二个独立 HTTP 抓取。E7 是单一参与者经验与评价。至少两个独立生产者家族支持功能及其社会语境；精确上线日、全部部署配置仍缺独立同日证据。

## 3. 时点与实物观察

- 2004-06-15/16：E3 记录有用户希望分出繁体站，另一参与者主张合用一站、按偏好自动转换。只证明争论存在，不证明意见比例或整个社区已经一致。
- 2004-09-16：E1 原始 diff 的 LanguageZh 类继承 LanguageUtf8，引用简体/繁体语言文件和 ZhConversion。getPreferredLanguage 从 HTTP_ACCEPT_LANGUAGE 查找 zh- 后两字母，缺省为 cn；simp2trad/trad2simp 使用两张表与 PHP strtr；convert 还有手工区段和调试输出。**这是开发阶段确切实现，不是当日中文维基线上代码**。调试输出和注释中的限制尤其不能忽略。
- 2004-12-03：E2 beta1 公告列出简繁转换为新增功能；E9 对应归档目录可读。12-23 的生产上线说法来自 E8 后出说明，未取得该日独立的生产部署日志。
- 2005-04-12：E4 开发者区分显示标题转换与查找内部链接目标：若某变体标题不存在，解析器可依转换表找到另一标题；已有重定向时存在优先条件。这个机制不同于服务器发送 HTTP 301/302，后者仍需响应头证明。
- 2005：E5 作者说明页面可混用简繁，按读者偏好于渲染阶段转换，不需要先判断整页原来属于哪一种字形；初始表据作者称来自 Unihan 4.1、SCIM、libtabe，MediaWiki 命名空间内可维护规则，文章内可手工指定例外。未独立核查各上游表字节。
- 2007-02-02：E7 对字形转换与地区词汇替换相混提出批评。与 E5 对初期反馈的积极评价并列，而不把前者视为技术失效普遍统计。
- 2009：E6 对地区词汇差异、Unicode 与转换机制的分析，提供同一历史阶段的独立研究对照。

## 4. 对旧网复原的含义（D：推论，不是历史截图）

原文字节、字符解码、服务器应用层词汇转换、显示标题、数据库页面标题/ID、内部链接目标是六个不同层次。即便 UTF-8 已正确解码，渲染出来的汉字和词也可能不是存储原文；即便保存了条目旧版本，仍不能假定以今天的规则重新渲染的内容就是旧时读者所见。两份不同字形的页面不自动等于两篇独立条目。

具体可证伪假设：固定同一原文、软件修订、转换表和配置，只改变 Accept-Language 或用户语言偏好，记录显示正文、标题、内部链接及 HTTP 跳转。E1 证明早期代码读取浏览器请求头，E5 证明作者描述的渲染层机制；不把 E1 的默认策略外推到 2005 或之后。缓存、站点配置、实际请求头、后续规则变化都是竞争解释，须固定。浏览器解码与字体问题应单独测量。现代 OpenCC 输出不是历史 MediaWiki 输出。

## 5. 档案/缺失清单

- 已核验的是历史源代码 diff 的现存档案呈现、邮件、论文文本和发行目录。原始源文件 bytes、完整构建树、hash、实际部署 commit 未取得。
- 尝试打开 r5246 及 GitHub raw 的 1.4.0 LanguageZh.php/LanguageConverter.php 路径未返回文件；不能推定修订或文件不存在。发行包本轮未下载。
- Wayback 请求目标 https://web.archive.org/web/20050101000000/http://zh.wikipedia.org/ 未取得页面，指定日期只是查询目标而非已证实 capture datetime；未取得 CDX 元数据、WARC、历史 HTML、HTTP Content-Type、Vary、charset、字体、CSS、JS、Cookie、插件或资源清单，亦未实测历史浏览器。Common Crawl 与 ArchiveTeam 无逐项查询结果，本轮不评价其覆盖率。
- [Static dumps](https://meta.wikimedia.org/wiki/Static_dumps) 与 [Data dumps](https://meta.wikimedia.org/wiki/Data_dumps) 为后续入口；未取得特定 2004/2005 中文 HTML dump。数据库导出不等于原始 HTTP 响应。
- 后续最小步骤：从 E9 取得 1.4beta1 与 1.4.0，核验包 hash、静态 diff 与表；选公开非人物条目的一次历史修订及当期转换表，记录两者 revision ID；找到真实 capture 后才记录请求与响应状态。历史软件仅在离线隔离环境实验；人工补用的规则、HTML 或运行结果一律标 reconstruction。

## 6. 已证实 / 高概率 / 不知道

已证实：2004 年 9 月已经有具备转换逻辑的代码提交；12 月 beta 发行公告明确列出转换；2005 年开发者文档描述了渲染、标题和内部链接变体处理；2007 年可见独立用户对此提出异议。
高概率：语言变体选择与转换表版本是旧中文维基页面复原的重要控制条件（D，待实测）。
不知道：精确生产启用时点、某一历史读者请求时的规则/语言状态、页面级跳转链及真实视觉呈现、原始字节是否完全可得。不能把 2004 开发代码当生产网页，也不能据独立论文推出全网首创、用户满意率或所有条目合并。

复原程度：算法机制可部分从代码 diff 核查，历史网页视觉/HTTP/交互尚不可可靠复原。建议本文件作为 M2 平台谱系与 M3 控制变量的来源，不新开完整 case，不修改 ROADMAP 验收。隐私：仅研究公开技术材料，不复制邮件地址、普通用户日志或已删除条目。版权：仅记录 locator、日期、符号名与自写摘要；论文与软件分别按各自许可，不转载长篇正文或原始代码树。
