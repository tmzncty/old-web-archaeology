# CLDP 中文 HOWTO：1998–2002 年 HTML 离线发行与编码证据

> 2026-12-17；bounded artifact-acquisition note，非 M1 完整案例、非 M3 实测。
> 基线：main 可见最新提交 3bc80ba33be708df9d99f9565f13f63c8e153562。
> 研究单位：CLDP 文档发行物及其 Debian 打包版本；不是整个 linux.org.tw 网站。

## 1. 查重与目标

已检查目录树、README、ROADMAP、RESEARCH_PLAN、METHOD、PRIOR_ART、M3 协议及相关旧研究。默认分支已有 Discuz 7.2 多编码包、Netscape CJK 环境、光盘离线网页、Carboy 用户侧副本等笔记；针对 CLDP / doc-linux-zh 的默认分支代码搜索未返回匹配（不能保证搜索索引完整）。本切片不另造通用 state-gap 理论，而是补一个具有可定位历史 HTML 发行包的实验材料来源。

M3 协议要求历史响应字节及捕获元数据，离线发行物只可作为编码/渲染控制样本，不自动满足历史 HTTP capture 门槛。M0 独立编目验收、M1 三类完整案例仍未完成。

## 2. 可复核证据

均于 2026-12-17 访问。日期区分文档版本、发行记录日期、当前目录 mtime 与访问日期；没有 Wayback capture datetime 的条目不填一个假日期。

### E1 — CLDP 作者文档，A（原始同时代文本的现存派生呈现）

- Linux Chinese HOWTO English Version, v1.04, 1998-06-02。
- 现存 HTML 文本：<https://www.faqs.org/docs/Linux-HOWTO/Chinese-HOWTO.html>。
- 定位：§1.1、§1.3、§1.4、§10.1；实际打开并阅读了文本。
- §1.1 说明此文档先以中文写成再译成英文；§1.3 列举纯文本、HTML、PostScript、SGML 四种发行形态，并给出 FTP 与在线阅读入口。
- 历史 locator：`ftp://ftp.phys.ntu.edu.tw/pub/CLDP/howto-translations/`、`http://www.phys.ntu.edu.tw/~cwhuang/pub/os/linux/CLDP/Chinese-HOWTO.html`、`http://www.linux.org.tw/CLDP/`。
- §10.1 描述 CLDP 翻译协作及中文 SGML 工具讨论。
- 独立来源家族：CLDP 作者/项目。现代 faqs.org HTML 是现存文本呈现，未证明与 1998 原站 HTML 字节或布局一致；不能据英文版当前 HTTP header 推出中文版历史 charset。

### E2 — Debian 发行记录，A（同时代项目记录的邮件存档副本）

- New Debian sparc Packages，2000-01-03 09:05:04 UTC。
- 实际打开：<https://www.mail-archive.com/debian-changes@lists.debian.org/msg09152.html>，定位两段 doc-linux-zh / doc-linux-zh-s（当前文本提取约 312–336 行）。
- 原项目列表的对应记录 locator：<https://lists.debian.org/debian-changes/2000/01/msg00005.html>（检索可见；未将其另计为独立来源）。
- 记录 `doc-linux-zh` 为 Big5 繁体 HTML HOWTO，版本 98.09-1 → 1999.12-1；上游版本日期 1999-12-27。
- 记录 `doc-linux-zh-s` 为 GB 简体 HTML HOWTO，版本 1999.12-1 → 1999.12-2；更新上游普通 HOWTO 1999-12-27 和 mini HOWTO 1999-12-23。
- 维护者记载旧简体包曾出现中文字符为空白的问题；本轮只确认该缺陷报告存在，未判断损坏究竟发生于转换、打包、源文件还是显示阶段，亦未实际复现。
- 独立来源家族：Debian 下游打包维护记录，不等于 CLDP 作者说明的转载。不同架构的自动邮件公告同属此家族，不能重复计数。

### E3 — 现存 Debian 官方归档索引，A（当代归档目录观测；非历史页面抓取）

实际打开：
- <https://archive.debian.org/debian/dists/slink/main/source/doc/>：列出 `doc-linux-zh_98.09-1.dsc` 和 `doc-linux-zh_98.09-1.tar.gz`，目录显示 1998-09-10 18:52，后者约 730K。
- <https://archive.debian.org/debian/pool/main/d/doc-linux-zh-s/>：列出 `doc-linux-zh-s_2001.01.orig.tar.gz`（2001-04-16 16:52，1.8M），以及 `doc-linux-zh-s_2001.01-1.1_all.deb`、对应 .dsc 与 .diff.gz（2002-04-08 23:02）。
- 家族仍属 Debian；与 E2 不额外凑成第三个独立历史叙述。
- 索引可读，但 .dsc 打开失败，压缩包未取得；所示 mtime 与近似大小不是本轮实测文件 hash、上传日期或 HTTP capture。

### E4 — ibiblio LDP 公开镜像目录，A（当代归档索引观测）

- 实际打开 <https://www.ibiblio.org/pub/linux/docs/HOWTO/translations/zh/html/>，找到 `Chinese-HOWTO-html.tar.gz`，目录显示 1998-06-22 00:00、38K。
- 同一发行树 <https://www.ibiblio.org/pub/Linux/docs/howto/translations/zh/sgml/> 与 <https://www.ibiblio.org/pub/Linux/docs/howto/translations/zh/gb/> 提供 SGML 与 GB 文本版本的候选目录；不能从目录名断定任一包内部文件的实际编码。
- 此为 LDP 分发/保存路径，和 CLDP 内容本身存在继承关系，不能拿多个镜像 URL 增加历史事实的独立来源数。

### E5 — Debian 现存项目链接页，A（当前可读项目文档，历史版本日期未知）

<https://www.debian.org/international/chinese/related_links> 的 Linux 中文文档计划段落列有 Big5/GB 镜像。
实际点击 `https://people.debian.org/~foka/CLDP/`、`https://people.debian.org/~foka/CLDP/gb/` 未能取得内容；只记录当前访问链失败，不称站点死亡，不倒填该链接页形成日期。

## 3. 时点与可复核结论

| 日期 | 证据 | 结论 |
|---|---|---|
| 1998-06-02 | E1 | 项目文档自述多格式发行及在线/FTP入口 |
| 1998-06-22 | E4 | 当前镜像目录给出的 HTML 压缩包 mtime |
| 1998-09-10 | E3/E2 | Debian 旧版本归档目录时间与后续版本记录相容 |
| 1999-12-23/27 | E2 | 下游维护者所记上游文档版本 |
| 2000-01-03 | E2 | Big5、GB HTML 分包与简体包缺陷修订记录 |
| 2001-04-16 / 2002-04-08 | E3 | 现存 Debian 归档所示简体后续发行物 mtime |

已证实：CLDP 作者自述多格式分发；独立的 Debian 维护记录确认两种中文编码 HTML 包及一次简体版本修订；现代归档目录提供可定位的发行物。
高概率：历史打包 HTML 可成为离线编码对照材料，需实物核验。
不知道：任何包内具体文件字节、内部目录结构、实际 charset/meta、1999 缺陷的技术根因、原始 Web 页面与包内 HTML 是否等同、原站 HTTP 状态或布局、历史浏览器真实呈现。
C 级后来回忆：本轮未采用，不编造一条回忆用于满足验收。

## 4. 下一次最小取证（D 级预注册，尚未执行）

优先获取上述 ibiblio 单个 HTML tar.gz 与 Debian 两个时代的文档包；保存下载 URL、取得日期、HTTP 状态/headers、实际大小、SHA-256，以及归档方历史校验值（若取得，分开记录）。从可信归档只读下载，不安装历史包，不执行脚本；用 tar 列表或 dpkg-deb 的静态数据检查，限制解压大小并防止路径穿越。先核对一个同题文档是否存在于两版中。

对被选的同题 HTML：
1. 固定原始 bytes，记录文件路径、hash、meta charset、严格 Big5/GB2312/GBK/UTF-8 解码结果及失败位置。单一解码器成功不等于真实编码已确定。
2. 检查相对链接、图片、样式与 script 引用；把包内缺件、外部 URL 未验证、原站缺件分开。
3. 若生成现代 UTF-8 转换副本或本地 HTTP 回放，显式标为 reconstruction；人为设置的 Content-Type 与历史 HTTP header 分开。
4. 可在受控浏览器中比较同一文档的显示；任何历史浏览器测试仍须记录实际版本、字体、locale、viewport。离线实验不声称满足 M3 的历史 capture 条件。
5. 若能取得 1999.12-1 与 -2，才可比较所报空白缺陷；若仅有 2001 包，禁止声称已重现 1999 缺陷。

## 5. 本轮负结果和边界

尝试从 ibiblio 的明确 HTML 压缩包 URL 取得二进制，当前执行环境 DNS 解析失败，未产生下载字节、hash 或包内清单；两个 .dsc 链接在当前 Web 访问链无法打开。未将访问失败解释为公开服务器永久失效。未取得两个真正历史 capture，未执行旧浏览器，也未产生可用于 M3 验收的观察差异。

本轮提交仅为本文件（证据 locator、来源家族、版本时点、缺失项和实物取得协议）；不更改 ROADMAP、sites.csv 或 M3 验收。若将来能取得原件，再在 `experiments/browser-matrix/` 记录实际测量。保存引用和自写分析，不提交原始包/镜像，不转载作者邮箱或个人数据。E1 §1.4 的许可陈述含非商业条件，不默认其覆盖所有翻译、后续版本或资源；分别核验后才决定最小再发布范围。
