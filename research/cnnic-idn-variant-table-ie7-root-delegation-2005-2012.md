# 中文域名的三层身份：CNNIC 字表、IE7 地址栏与根区委派（2005—2012）

> 2026-12-31；bounded technical artifact note，非 M1 完整站点案例、非 M3 浏览器验收。
> 基线：main 8be92f416a2ec09a7be51fcc904750c9fb691758，356 个树条目，非截断；PR #25 已合并，开工时无 open PR。

## 1. 去重、对象与问题

核对 ROADMAP、RESEARCH_PLAN、METHOD、PRIOR_ART、AGENTS、近期提交、全树及相关研究。已有 3721 地址栏网络实名、Netscape CJK 环境、中文维基服务器变体渲染等材料；Punycode / 中文域名的仓内代码搜索均未返回结果（搜索索引不保证完整）。本轮选择 DNS 国际化标签及其注册变体、地址栏显示和委派身份，不将 3721 的关键词映射与 IDNA DNS 混为一谈，也不重复正文简繁转换研究。重点为 M3 环境变量与页面/域名失踪链的证据方法。M0 编目验收、M1 完整案例、M2 结构数据集、M3 五项实测均仍未完成。

对象：CNNIC 的中文 .CN 注册表及 .中国/.中國 顶级域；微软.CN 仅作为 2006 年同期媒体可定位的浏览器演示例。时间：2005—2012，2004 年技术指南作前史。问题：显示字符串、ASCII DNS 标签、注册变体和实际可访问站点分别由什么决定？历史官方文献能否在标签一级出现互相冲突的描述？

## 2. 证据索引（访问日期均为 2026-12-31）

| ID | 时间 | 等级 / 来源家族 | 具体定位与支持范围 |
|---|---|---|---|
| IDN-01 | 2004-04 | A，JET 技术指南 | RFC 3743，<https://datatracker.ietf.org/doc/rfc3743/>，题名及状态；Informational 而非 Internet Standard。为后续变体注册规则提供框架。 |
| IDN-02 | 2005-03-31 | A，CNNIC 注册表历史文档，由 IANA 保存 | <https://www.iana.org/domains/idn-tables/tables/cn_zh-cn_4.0.ht>，页首 TLD CN / zh-CN / Version 4.0 / Effective Date；实际打开 19593 行的当前文本表示，检查 U+56FD、U+570B 两行及其引用来源编号。IANA 历史表索引 <https://www.iana.org/domains/idn-tables/archived-tables.html> 标记旧版，不能将 v4.0 当成当前政策。 |
| IDN-03 | 2006-06（归档文件名 27jun06） | A，微软厂商技术演示 | Michel Suignard, Microsoft Corp, International Domain Names in IE7, <https://www.icann.org/en/system/files/files/suignard-idn-ie7-27jun06-en.pdf>，12 页；实际打开并目视核对 PDF 第3、4、5页（零基索引2、3、4）。第3页语言偏好对话框中可设置地址后缀 .jp / .中国；第4页为日文 IDN 地址栏实例（海外对照，不当成中文站点）；第5页说明语言/文字熟悉度影响 Unicode 或 Punycode 显示。末尾资源提到 IE7 Beta 2，故不推及所有正式版配置。 |
| IDN-04 | 2006-05-09（报道4月20日演示） | B，《中国青年报》经新浪 | <https://tech.sina.com.cn/i/2006-05-09/0748928485.shtml>，前四段：报告 IE7 中文.CN 直接输入演示，与旧版本完整协议前缀的用法对照。仅证明同期报道及其现场描述，不验证旧版回退服务的实现或可用性。 |
| IDN-05 | 2006-11-22 | B，中新社经新浪 | <https://tech.sina.com.cn/i/2006-11-22/20351251646.shtml>，开头两段：记者记录 IE7 地址栏输入微软.CN 到达微软官方网站。目标路径、状态码及请求链未记载。报道中预测普及的表述不是实际使用率。与 IDN-04 不拿同一厂商宣称重复计数；独立记者的具体观察可作交叉检查。 |
| IDN-06 | 2006-10 | A，CNNIC/TWNIC 等技术作者 | RFC 4713 <https://www.rfc-editor.org/rfc/rfc4713.html>，§3.2–3.3：简繁优选变体、最多三条标签（在所述步骤后）、可选上下文处理；Informational，不是普适 DNS 同义规则。与 IDN-02 存在机构关联，不能算独立注册政策家族。 |
| IDN-07 | 2010-06-07 | A，IANA/ICANN 委派评估报告 | <https://www.iana.org/reports/2010/zhongguo-report-07jun2010.html>，Factual Information / String：列出简繁字串的 Unicode code points 及 ASCII-compatible encoding。 |
| IDN-08 | 2010-06-25 | A，ICANN 董事会决议 | <https://www.icann.org/en/board-activities-and-meetings/materials/approved-resolutions-regular-meeting-of-the-icann-board-of-directors-brussels-25-06-2010-en>，§2，2010.06.25.16；当前可读正文的 Whereas 中两个编码对应关系与 IDN-07 相反，见下文。决议批准两域委派这一结论仍成立。 |
| IDN-09 | 2010-07-08（现存数据库回列历史日期） | A，当前 IANA 根区数据库记录，不是当日快照 | <https://www.iana.org/domains/root/db/xn--fiqs8s>、<https://www.iana.org/domains/root/db/xn--fiqz9s.html>，String Information / Technical Status，两条均标示自 2010-07-08 委派。与 IDN-07/08 属同一治理链，不当成第三方独立历史源。 |
| IDN-10 | 2012-05-28 公告 / 2012-10-29 指定实施 | A，CNNIC 政策原文的现存迁移页面 | <https://www.cnnic.cn/n4/2022/0831/c57-10186.html>，正文日期与第1条；宣布中文.CN 与中文.中国 分别注册和服务。URL 路径含 2022 并不等于公告形成于2022。该材料不能单独证明实施当日每个注册项的实际变更。 |

独立来源家族至少包括 CNNIC/TWNIC 注册规则、微软实现文档、新闻记者的现场记录、IANA/ICANN 治理及根区资料。它们各自支持不同层面的命题，不将镜像、转述、同一发布会宣传、同一治理链当作独立重复证据。未找到需要引用的 C 级亲历回忆；不凭空补写。本轮所有来源是当前可读的历史文件呈现或现存数据库，未记录为历史网页 capture datetime。

## 3. 实物证据：2005 注册表不是一张通用简繁转换表

IDN-02 自述参考 Unicode 3.2、《简化字总表》、《汉语大字典》、Unihan、GB2312、Big5 等不同资料。U+56FD（国）条含 U+570B（國）及其他变体记录，U+570B 行也含 U+56FD。逐字查看了这两个行标识（当前提取文本约2238、2251行）。这是可以直接定位的历史技术数据，而非今日从简繁映射库回推。

RFC 4713 §3.2 对注册时产生的原始、简体优选、繁体优选标签作出限定；§3.3 明确指出字符是否可替换与上下文有关。注册候选、保留、实际写入区文件的标签不能压成一个通用等价关系。此处不复刻完整表或把注册规则用于推断网页正文、任意异体字或域名归属。

## 4. 源文献冲突与本轮实测（D / modern experiment）

2010 年 6 月 7 日 IANA 评估报告把 中国 对应 xn--fiqs8s、 中國 对应 xn--fiqz9s；现存 6 月25日 ICANN 正式决议网页的前言却将两者编码反列。两条根区数据库记录支持前者。现可见的决议和会议记录也可能来自同一编辑过程；本轮没有取得当日签署文件或历史 HTML 字节，不能断言错误一定在2010年形成，更不能据此推断实际 DNS 区文件曾登记错误。

为独立检查标签编码，实际执行了本机 CPython 3.13.5 标准库 encodings.idna（IDNA2003）；不访问网络、不运行历史软件、不进行 DNS/HTTP 请求。复现命令：

```python
for s in ["中国", "中國", "微软.cn", "微軟.cn", "微软。cn", "微软．cn"]:
    a = s.encode("idna").decode("ascii")
    print(repr(s), a, a.encode("ascii").decode("idna"))
```

实际输出：

| 输入 | ASCII 表示 | 回解 |
|---|---|---|
| 中国 | xn--fiqs8s | 中国 |
| 中國 | xn--fiqz9s | 中國 |
| 微软.cn | xn--g5ty67h.cn | 微软.cn |
| 微軟.cn | xn--g5t936h.cn | 微軟.cn |
| 微软。cn | xn--g5ty67h.cn | 微软.cn |
| 微软．cn | xn--g5ty67h.cn | 微软.cn |

实验确认字形变化和分隔符规范化不是同一种操作；普通 IDNA 编码不会把简繁写法自动变为同一 ASCII 标签。该实验只复核编码映射，不证明域名注册、解析、委派状态或两个地址曾到达同一网站；并非在 IE7 上实测。没有历史浏览器及原始网页时，不将其计为 M3 五项环境差异。官方文献内部编码反列的原因仍未知，应保留错误文本定位而非静默更正原件。

## 5. 历史时间线和可复原性

- 2005-03-31：CN 中文字表 v4.0 生效日期（IDN-02）。
- 2006-04—11：同期报道和微软技术资料表明 IE7 引入原生 IDN 相关地址栏支持，且显示受语言环境影响（IDN-03/04/05）。
- 2006-10：中文域名变体注册建议发布（IDN-06）。
- 2010-06-07、06-25、07-08：委派评估、批准、现存数据库记载的委派日期分别成立（IDN-07/08/09）。
- 2012-05-28、10-29：公告形成和指定独立注册服务的日期分别记录（IDN-10）。

已证实：历史字表存在；厂商文档有具体语言偏好界面及 IDN 显示规则；同期记者观察到微软.CN 演示；两种顶级域编码不同且当前官方文献有不一致的编码对应；CNNIC 2012 公告提出分别注册服务。
高概率（D）：搜集旧站点地址时，保留用户输入原串、浏览器显示串和 ASCII 标签比只存一个规范化 URL 更可靠。注册变体的历史关联需要时点和来源；不能由字表自动补全。
不知道：微软.CN 在2006/2012 的注册明细、DNS记录、重定向目标、历史 HTTP 响应、浏览器实际语言配置和资源状态；旧版中间引导页实现；2012 独立注册后某个具体域名是否失效；决议反列的形成时间。无原始网页和两个可对照的历史 capture，结构与编码层复原中高，具体网页视觉、交互与存续链复原低。

## 6. 档案侦察与下一步

本轮尝试 Wayback Availability API 的两个公开查询：<https://archive.org/wayback/available?url=xn--g5ty67h.cn&timestamp=20061122> 与 <https://archive.org/wayback/available?url=xn--g5ty67h.cn&timestamp=20121029>；当前工具均返回不可访问，未获得任何 JSON 或 capture datetime。另以该 ASCII 标签/中文域名搜索 Wayback 及 ArchiveTeam 相关材料，无有效对象级历史捕获结果；未验证 Common Crawl 索引、未找到可定位 WARC/WACZ 或博物馆展件，不把未验证记为不存在。没有主文档，因此子资源、HTTP/charset、脚本、插件、布局均不可评估。

D 级建议：后续域名谱系的 evidence 记录将 typed string、display string、ASCII label、registry variant relation and date、DNS observation date、HTTP final URL、capture datetime 分列。历史 IE 测试采用隔离环境、固定非真实站点测试材料，记录 OS/build/locale/language preference；不运行未知控件，不猜测历史 DNS，不访问用户私密数据。实验必须标 reconstruction；本轮不增加 schema 强制字段、不修改 ROADMAP，不把技术对象硬算入 M1 三类平台。

## 7. 入库与边界

本轮只新增此笔记，作为已有 3721、Netscape、zhwiki 研究的相邻 DNS/浏览环境证据；未来若完成实际捕获可在 cases/ 与 experiments/browser-matrix/ 另行登记。不保存完整字表、演示 PDF、新闻正文、历史安装程序或 WHOIS 联系人数据，仅保存来源、定位、必要的字符标识和自写分析。现代归档可读不等于可重发布。未对任何真实域名发起注册、修改、认证或探测性测试。
