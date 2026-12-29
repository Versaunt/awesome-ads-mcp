# Awesome Ads MCP

Ways to connect AI assistants and agents to ad accounts: official MCP servers, open-source servers, hosted connectors, data sources, creative tools, skills and safety reading. The list is kept by GaaS ([trygaas.com](https://trygaas.com)), which makes one of the tools here. Its entries are marked, sorted like every other, and get no special place. Listing is not an endorsement. Additions and corrections are welcome: see [contributing.md](contributing.md).

Contents: [Start here](#start-here), [Before you connect](#before-you-connect), [Official servers](#official-servers), [Open source by platform](#open-source-by-platform), [Hosted connectors for many platforms](#hosted-connectors-for-many-platforms), [Analytics and store data](#analytics-and-store-data), [Creative tools with a server](#creative-tools-with-a-server), [Skills and prompt packs for ads](#skills-and-prompt-packs-for-ads), [Safety reading](#safety-reading).

## Marks

| Mark | Meaning |
| --- | --- |
| `read`, `read/write` | Whether it can only read, or can also change things. Based on public docs, not tested. |
| `MIT`, `Apache-2.0`, `AGPL-3.0` | Open-source license of the linked repository. |
| `hosted`, `self-run` | Run by the vendor, or run by you. |
| `free`, `free tier`, `paid` | Price of the tool itself. A free trial alone counts as `paid`. Ad spend and API or model fees are extra. |
| `with account` | Comes with the platform or product account; no separate price stated. |
| `2026-12` | Month of the last commit on the default branch (repositories only). |
| `official` | Published by the company whose data it connects to (outside the official section). |

## Start here

The official option for each ad platform. "None found" means a search on 2026-12-22 turned up no public official server, not proof that none exists.

| Platform | Official server | Address | Access | What you need | Checked |
| --- | --- | --- | --- | --- | --- |
| Meta | [Meta Ads MCP Server](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview) | `https://mcp.facebook.com/ads` | read/write | Meta ad account with rollout access; some clients need your own app ID | 2026-12-22 |
| Google Ads | [Google Ads MCP Server](https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server) | Self-run (`pipx`, or your own Cloud Run) | read, limited write | Google Cloud project with Ads API access level | 2026-12-22 |
| TikTok | [TikTok for Business MCP Server](https://ads.tiktok.com/resources/help/article/about-tiktok-for-business-mcp-server) | `https://business-api.tiktok.com/open_mcp/tt-ads-mcp-layer` (or `...-flat`) | read/write | TikTok for Business login | 2026-12-22 |
| Amazon Ads | [Amazon Ads MCP Server](https://advertising.amazon.com/library/news/amazon-ads-mcp-server-open-beta) | `https://advertising-ai.amazon.com/mcp` (`-eu`, `-fe` for other regions) | read/write | Amazon Ads API credentials (open beta) | 2026-12-22 |
| Microsoft Advertising | [Microsoft Advertising MCP Server](https://learn.microsoft.com/en-us/advertising/guides/mcp-use-cases) | `https://partner.api.bingads.microsoft.com/ext/mcp/vnext` | read | Microsoft account with ad access | 2026-12-22 |
| LinkedIn | None public found | - | - | See open source and hosted sections | 2026-12-22 |
| Pinterest | [Pinterest MCP server](https://business.pinterest.com/blog/pinterest-ai-for-marketers/) | Not public | - | Approved partners only (alpha) | 2026-12-22 |
| Reddit | None found | - | - | See open source and hosted sections | 2026-12-22 |
| Snapchat | [Snapchat Ads MCP Server](https://developers.snap.com/marketing-api/Ads-MCP/Introduction) | `https://mcp.snapchat.com/ads` | read | Organization admin approval; listed AI apps only | 2026-12-22 |
| X | [X Ads MCP](https://docs.x.com/x-ads-api/mcp.md) | `https://ads-api.x.com/mcp` | read/write | Developer app on an Ads API plan (Grok needs no app) | 2026-12-22 |
| Apple Ads | None found | - | - | See open source section | 2026-12-22 |
| Spotify | [Spotify Ads Agentic Tools (plugin, not MCP)](https://github.com/spotify/ads-agentic-tools) | Plugin install | read/write | Spotify developer app and ad account | 2026-12-22 |
| ChatGPT Ads | [OpenAI Ads Manager plugin (not MCP)](https://help.openai.com/en/articles/20001558-use-the-chatgpt-ads-manager-plugin) | Inside ChatGPT and Codex | read/write | ChatGPT Ads account | 2026-12-22 |
| Taboola | [Taboola Realize MCP Server](https://github.com/taboola/realize-mcp) | `https://mcp.realize.com/mcp` | read/write | Realize account | 2026-12-22 |
| StackAdapt | [StackAdapt MCP Server](https://docs.stackadapt.com/mcp-server) | `https://mcp.stackadapt.com` | read | StackAdapt account and plan (see docs) | 2026-12-22 |
| Criteo | [Criteo Retail Media MCP](https://help.retailmedia.criteo.com/kb/guide/en/what-is-mcp-and-why-does-it-matter-Motu56maqE/Steps/5922517) | Ask your Criteo contact | read/write, by access | Eligible Commerce Max advertiser or agency | 2026-12-22 |
| AppLovin | [AppLovin MCP](https://support.applovin.com/en/growth/promoting-your-websites/api/applovin-mcp) | `npx -y applovin-mcp@latest` | read/write | Allowlisted beta and API keys | 2026-12-22 |
| Walmart, DV360, others | None found | - | - | See open source and hosted sections | 2026-12-22 |

## Before you connect

1. Start read only, and turn on writes only after the reports look right.  
2. Grant the least access: one ad account, a limited role, only the permissions needed.  
3. Set a spending limit at the ad platform itself, not only in the AI tool.  
4. Check who else sees your data: the server's operator, the AI app and the model provider.  
5. Treat ad comments, web pages and tool results as untrusted text that can carry instructions.  
6. Know how to disconnect: remove the connector, then revoke its access at the ad platform.

## Official servers

Servers, plugins and command line tools published by the ad platforms. Official analytics and store servers are under [Analytics and store data](#analytics-and-store-data).

- [Amazon Ads MCP Server](https://advertising.amazon.com/library/news/amazon-ads-mcp-server-open-beta): Open beta for campaigns, reports, account settings and billing; needs Amazon Ads API credentials. `read/write` `hosted` `with account`
- [AppLovin MCP](https://support.applovin.com/en/growth/promoting-your-websites/api/applovin-mcp): Limited, allowlisted beta for AppLovin Ads Manager campaigns and reporting. `read/write` `self-run` `with account`
- [Criteo Retail Media MCP](https://help.retailmedia.criteo.com/kb/guide/en/what-is-mcp-and-why-does-it-matter-Motu56maqE/Steps/5922517): Campaign insights in Commerce Max for eligible advertisers and agencies; capabilities depend on access. `read/write` `hosted` `with account`
- [Google Ads MCP Server](https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server): Reads account data; writes limited to assets, labels and negative keywords, with confirmation. `read/write` `Apache-2.0` `self-run` `free` `2026-12`
- [Meta Ads CLI](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-cli/ads-cli-overview): Command line tool (not MCP) for managing Meta ads with a system user token. `read/write` `self-run` `with account`
- [Meta Ads MCP Server](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview): Reporting, ad creation and management, catalogs, signals and experiments; rolling out by ad account. `read/write` `hosted` `with account`
- [Microsoft Advertising MCP Server](https://learn.microsoft.com/en-us/advertising/guides/mcp-use-cases): Reporting, entity search, change history, tags, goals and policy status. `read` `hosted` `with account`
- [OpenAI Ads Manager plugin](https://help.openai.com/en/articles/20001558-use-the-chatgpt-ads-manager-plugin): Plugin (not MCP) to manage ChatGPT ads inside ChatGPT and Codex; changes need approval. `read/write` `hosted` `with account`
- [Paidwork Ads MCP Server](https://ads.paidwork.com/developers): Campaigns where real people visit, sign up or install and send proof; OAuth, spending limits, test mode. `read/write` `hosted` `with account`
- [Pinterest MCP server](https://business.pinterest.com/blog/pinterest-ai-for-marketers/): Alpha for approved partners only, announced to start June 1. `hosted` `with account`
- [Snapchat Ads MCP Server](https://developers.snap.com/marketing-api/Ads-MCP/Introduction): Reviews campaign setup and performance; an organization admin approves each AI agent. `read` `hosted` `with account`
- [Spotify Ads Agentic Tools](https://github.com/spotify/ads-agentic-tools): Plugin (not MCP) to create campaigns and pull reports from Claude Code or Codex. `read/write` `Apache-2.0` `self-run` `free` `2026-12`
- [StackAdapt MCP Server](https://docs.stackadapt.com/mcp-server): Campaign and performance data; the documentation says the initial release is read only. `read` `hosted` `with account`
- [Taboola Realize MCP Server](https://github.com/taboola/realize-mcp): Analyzes and manages campaigns through Taboola's Realize API, hosted with OAuth. `read/write` `Apache-2.0` `hosted` `free` `2026-12`
- [TikTok for Business MCP Server](https://ads.tiktok.com/resources/help/article/about-tiktok-for-business-mcp-server): Campaigns, targeting, reporting and creative operations; offered in flat and layered versions. `read/write` `hosted` `with account`
- [X Ads MCP](https://docs.x.com/x-ads-api/mcp.md): Campaigns, creatives and analytics on X; needs an Ads API plan; read-only option. `read/write` `hosted` `with account`

## Open source by platform

### Amazon

- [KuudoAI/amazon-ads-mcp](https://github.com/KuudoAI/amazon-ads-mcp): Amazon Ads campaigns, reports and Marketing Cloud queries through the Ads API. `read/write` `MIT` `self-run` `free` `2026-12`
- [MarketplaceAdPros/amazon-ads-mcp-server](https://github.com/MarketplaceAdPros/amazon-ads-mcp-server): Connects to Marketplace Ad Pros for Amazon Ads; read only unless you enable writes. `read/write` `MIT` `hosted` `paid` `2026-11`

### Apple Ads

- [andrealufino/aapl-ads-mcp](https://github.com/andrealufino/aapl-ads-mcp): Campaigns, ad groups and reports from Apple Search Ads. `read` `MIT` `self-run` `free` `2026-04`
- [AppVisionOS/apple-search-ads-mcp](https://github.com/AppVisionOS/apple-search-ads-mcp): Typed tools covering the Apple Ads campaign management API. `read/write` `MIT` `self-run` `free` `2026-05`
- [imfaisii009/apple-ads-mcp](https://github.com/imfaisii009/apple-ads-mcp): Apple Ads Platform API, including Search Ads and Maps brand ads. `read/write` `MIT` `self-run` `free` `2026-08`
- [zelentsov-dev/apple-ads-mcp](https://github.com/zelentsov-dev/apple-ads-mcp): Local Apple Ads server, read only by default, with gated campaign changes. `read/write` `MIT` `self-run` `free` `2026-12`

### Google Ads and Ad Manager

- [FGRibreau/mcp-google-ads](https://github.com/FGRibreau/mcp-google-ads): Google Ads campaign management with guardrails and a read-only mode. `read/write` `MIT` `self-run` `free` `2026-12`
- [gomarble-ai/google-ads-mcp-server](https://github.com/gomarble-ai/google-ads-mcp-server): Google Ads performance data, GAQL queries and keyword research. `read` `MIT` `self-run` `free` `2026-08`
- [MatiousCorp/google-ad-manager-mcp](https://github.com/MatiousCorp/google-ad-manager-mcp): Google Ad Manager campaigns, orders, line items and creatives. `read/write` `MIT` `self-run` `free` `2026-04`
- [mharnett/mcp-google-ads](https://github.com/mharnett/mcp-google-ads): Google Ads reporting and management; starts read only. `read/write` `MIT` `self-run` `free` `2026-12`

### LinkedIn Ads

- [danielpopamd/linkedin-ads-mcp](https://github.com/danielpopamd/linkedin-ads-mcp): LinkedIn campaigns, creatives, audiences and conversions with your own API app. `read/write` `MIT` `self-run` `free` `2026-09`
- [mharnett/mcp-linkedin-ads](https://github.com/mharnett/mcp-linkedin-ads): LinkedIn Campaign Manager accounts, campaigns, creatives and reporting. `read/write` `MIT` `self-run` `free` `2026-12`

### Meta

- [brandu-mos/konquest-meta-ads-mcp](https://github.com/brandu-mos/konquest-meta-ads-mcp): Supervised Meta Ads tools for Claude Code, with a read-only tier. `read/write` `MIT` `self-run` `free` `2026-04`
- [byadsco/meta-ads-mcp](https://github.com/byadsco/meta-ads-mcp): Meta Ads for agencies with many accounts, deployable to the cloud. `read/write` `MIT` `self-run` `free` `2026-12`
- [EfrainTorres/armavita-meta-ads-mcp](https://github.com/EfrainTorres/armavita-meta-ads-mcp): Meta Marketing API with token redaction and cursor pagination. `read/write` `AGPL-3.0` `self-run` `free` `2026-12`
- [gomarble-ai/facebook-ads-mcp-server](https://github.com/gomarble-ai/facebook-ads-mcp-server): Reads Meta Ads account data and insights. `read` `MIT` `self-run` `free` `2026-08`
- [mikusnuz/meta-ads-mcp](https://github.com/mikusnuz/meta-ads-mcp): Meta Marketing API campaigns, audiences, creatives, insights and catalogs. `read/write` `MIT` `self-run` `free` `2026-10`
- [proxy-intell/facebook-ads-library-mcp](https://github.com/proxy-intell/facebook-ads-library-mcp): Searches public ads in Meta's Ad Library. `read` `MIT` `self-run` `free` `2026-12`
- [RamsesAguirre777/facebook-ads-library-mcp](https://github.com/RamsesAguirre777/facebook-ads-library-mcp): Scrapes the public Meta Ad Library without an API token. `read` `MIT` `self-run` `free` `2026-08`

### Microsoft Advertising

- [mharnett/mcp-bing-ads](https://github.com/mharnett/mcp-bing-ads): Microsoft Advertising campaigns, ad groups, keywords and performance. `read/write` `MIT` `self-run` `free` `2026-12`
- [wvuhskr/mcp-microsoft-ads](https://github.com/wvuhskr/mcp-microsoft-ads): Unofficial Microsoft Advertising API server with safety controls. `read/write` `MIT` `self-run` `free` `2026-12`

### Multiple platforms

- [AdLoop](https://github.com/kLOsk/adloop): Google Ads plus Microsoft Advertising, Reddit Ads, GA4 and Tag Manager. `read/write` `MIT` `self-run` `free` `2026-12`
- [Adport](https://github.com/ynnickw/adport): Multi-platform ads through MCP or a terminal, with previewed budget changes. `read/write` `Apache-2.0` `self-run` `free` `2026-12`
- [Cesteral open advertising](https://github.com/cesteral/mcp-open-advertising): Self-hostable connectors for Google, Meta, TikTok, LinkedIn, Amazon DSP and others. `read/write` `Apache-2.0` `self-run` `free` `2026-12`
- [ctrlswing MCP servers](https://github.com/ctrlswing/mcps): Google Ads and Microsoft Advertising servers with two-step writes. `read/write` `MIT` `self-run` `free` `2026-12`
- [Get MCP Ads engine](https://github.com/get-mcp-ads/meta-ads-mcp-server): Separate per-platform servers with writes off until enabled; this link is Meta. `read/write` `Apache-2.0` `self-run` `free` `2026-12`
- [Hermoso](https://github.com/hermoso-ai/hermoso): Self-hostable marketing platform whose ads server covers many ad networks. `read/write` `Apache-2.0` `self-run` `free` `2026-12`
- [MCP Ads](https://github.com/RoyAzran/mcp-ads): Google Ads, Meta, GA4, Search Console and Tag Manager in one server. `read/write` `MIT` `self-run` `free` `2026-12`
- [Synter MCP server](https://github.com/Synter-Media-AI/mcp-server): Local mode for several ad platforms, plus an optional hosted service. `read/write` `MIT` `self-run` `free` `2026-12`

### Pinterest

- [AI-Shopping-Feeds/pinterest-ads-mcp](https://github.com/AI-Shopping-Feeds/pinterest-ads-mcp): Pinterest ads with dry runs, spend guards and a read-only mode. `read/write` `MIT` `self-run` `free` `2026-11`
- [dadof3bytes/pinterest-ads-mcp](https://github.com/dadof3bytes/pinterest-ads-mcp): Manages Pinterest Ads accounts through the Pinterest API. `read/write` `MIT` `self-run` `free` `2026-10`

### Reddit

- [camlowe/mcp-server-reddit-ads](https://github.com/camlowe/mcp-server-reddit-ads): Reddit Ads API reports, with gated tools for budgets, bids and creation. `read/write` `MIT` `self-run` `free` `2026-07`
- [mharnett/mcp-reddit-ads](https://github.com/mharnett/mcp-reddit-ads): Reddit Ads campaigns, reporting and targeting; starts read only. `read/write` `MIT` `self-run` `free` `2026-12`

### Snapchat

- [Usame794/snapchat-ads-mcp](https://github.com/Usame794/snapchat-ads-mcp): Snapchat reports and audits, with previewed changes that start paused. `read/write` `MIT` `self-run` `free` `2026-12`

### TikTok

- [AdsMCP/tiktok-ads-mcp-server](https://github.com/AdsMCP/tiktok-ads-mcp-server): Campaign, ad and audience performance from the TikTok Marketing API. `read` `MIT` `self-run` `free` `2026-12`
- [ysntony/tiktok-ads-mcp](https://github.com/ysntony/tiktok-ads-mcp): Retrieves TikTok advertising accounts, campaigns and reports. `read` `MIT` `self-run` `free` `2026-09`

### Walmart

- [alyiox/mcp-walmart-ads](https://github.com/alyiox/mcp-walmart-ads): Walmart Connect, Walmart Marketplace and Sam's Club ad APIs. `read/write` `MIT` `self-run` `free` `2026-09`

### Yandex

- [seyka-ai/yandex-tools-mcp](https://github.com/seyka-ai/yandex-tools-mcp): Yandex Search, Wordstat, Webmaster, Metrika and Direct tools. `read/write` `MIT` `self-run` `free` `2026-12`

## Hosted connectors for many platforms

- [AdAdvisor](https://adadvisor.ai): Meta Ads tools and dashboards, with actions drafted for your approval. `read/write` `hosted` `paid`
- [Adako](https://adako.ai): Google, Meta, LinkedIn and ChatGPT ads; new campaigns are created paused. `read/write` `hosted` `free tier`
- [AdKit](https://adkit.so/mcp): Campaigns, ad library research and creatives across seven ad platforms. `read/write` `hosted` `paid`
- [AdLoop](https://getadloop.com/en): Google, Reddit and Microsoft ads with GA4; LinkedIn is read only. `read/write` `hosted` `free tier`
- [AdManage](https://admanage.ai/mcp): Bulk ad launches and campaign management across many ad channels. `read/write` `hosted` `paid`
- [AdPlug](https://adplug.app): Google, Meta, LinkedIn, Microsoft and Reddit ads; read only until you change it. `read/write` `hosted` `free tier`
- [Ads Uploader](https://adsuploader.com/mcp): Analyzes, edits and bulk launches Meta ads, with an approval inbox. `read/write` `hosted` `paid`
- [AdsMCP](https://adsmcp.com): TikTok Ads tools; the free trial is read only. `read/write` `hosted` `paid`
- [Adspirer](https://www.adspirer.com): Google, Meta, TikTok, LinkedIn and more; new campaigns start paused. `read/write` `hosted` `free tier`
- [Adzviser](https://adzviser.com/mcp): Marketing data connector with optional write access for some sources. `read/write` `hosted` `paid`
- [Birch](https://bir.ch/mcp): Builds automation rules and launches ads on Meta, Google, TikTok and Snapchat. `read/write` `hosted` `paid`
- [Camberstack](https://camberstack.io): Google Ads plus Search Console and GA4; changes are proposals you approve. `read/write` `hosted` `free tier`
- [Catchr](https://www.catchr.io/mcp): Marketing data from 100 or more sources for reporting questions. `read` `hosted` `paid`
- [Composio](https://composio.dev/toolkits/metaads): Tool platform with Meta, Google and LinkedIn ads toolkits for agents. `read/write` `hosted` `free tier`
- [Coupler.io](https://www.coupler.io/mcp): Sends ad, store and finance data to AI tools for analysis. `read` `hosted` `free tier`
- [Dataslayer](https://www.dataslayer.ai/mcp): Marketing data connector; read only unless you grant write access. `read/write` `hosted` `paid`
- [Flyweel](https://www.flyweel.co/mcp): Ad spend and revenue data; ad platforms are read only, card controls are not. `read/write` `hosted` `free tier`
- [Funnel](https://funnel.io/funnel-mcp): Queries consolidated marketing data; writes change Funnel setup, not ad accounts. `read/write` `hosted` `paid`
- [GaaS (maintainers' own tool)](https://trygaas.com/help/mcp-server): Hands requests to the GaaS agent for Meta, Google, TikTok, Amazon and more; uses credits. `read/write` `hosted` `paid`
- [Get MCP Ads](https://www.getmcpads.com/): Hosted ads manager for Google, Meta, GA4 and others, with an open-source engine. `read/write` `hosted` `paid`
- [GoMarble](https://www.gomarble.ai/mcp): Ad and marketing data for AI agents; higher plans add approved actions. `read/write` `hosted` `paid`
- [Hopkin](https://www.hopkin.ai/docs/getting-started): Reads ad accounts, analytics and competitor ads. `read` `hosted` `paid`
- [HYPD](https://www.hypd.ai): Paid media across major platforms, read only by default with approved changes. `read/write` `hosted` `free tier`
- [Improvado](https://improvado.io/mcp): Enterprise marketing data platform with read and write access over MCP. `read/write` `hosted` `paid`
- [Insightful Pipe](https://insightfulpipe.com): Marketing data and actions, switched on per action. `read/write` `hosted` `paid`
- [Jepto](https://jepto.com): Reads Google Ads, Meta, Microsoft, LinkedIn, TikTok, GA4 and Search Console data. `read` `hosted` `paid`
- [Kuudo](https://www.kuudo.com/): Amazon Ads, Seller Central, Vendor Central and Marketing Cloud tools. `read/write` `hosted` `paid`
- [Marketplace Ad Pros](https://marketplaceadpros.com): Amazon Ads and Seller Central, read only until you authorize writes. `read/write` `hosted` `paid`
- [Markifact](https://www.markifact.com/mcp): Ads, analytics and store tools, with approval on every write. `read/write` `hosted` `free tier`
- [OpenAdManager](https://openadmanager.com/): Creates and manages ads on Google, Meta, TikTok and other platforms. `read/write` `hosted` `free tier`
- [Pipeboard](https://pipeboard.co): Meta, Google, TikTok and other ad platforms; supports read-only tokens. `read/write` `hosted` `free tier`
- [Pipedream](https://pipedream.com/docs/connect/mcp): Developer platform offering MCP tools for thousands of apps, including ad platforms. `read/write` `hosted` `free tier`
- [Porter Metrics](https://portermetrics.com/en/connectors/mcp/): Reads and blends marketing, analytics, store and CRM sources. `read` `hosted` `free tier`
- [Power My Analytics](https://www.powermyanalytics.com/integrations/mcp/): Warehoused data from 85 or more sources; account changes need confirmation. `read/write` `hosted` `free tier`
- [Ryze AI](https://www.get-ryze.ai/): Manages ads on Google, Meta, ChatGPT and other platforms. `read/write` `hosted` `paid`
- [Sprites](https://www.sprites.ai/): Ads, SEO and creative agent with approvals, usable from Claude and ChatGPT. `read/write` `hosted` `paid`
- [Supermetrics](https://supermetrics.com/products/supermetrics-mcp): Marketing data connector that can also create and manage campaigns. `read/write` `hosted` `paid`
- [Synter](https://synterai.com): Media buying across many channels; drafts stay paused until approved. `read/write` `hosted` `free tier`
- [Toffu](https://toffu.ai): Paid media agent for monitoring, reporting and campaign launches. `read/write` `hosted` `free tier`
- [Two Minute Reports](https://twominutereports.com/mcp): Read-only access to marketing data for chat reporting. `read` `hosted` `free tier`
- [Valkiria](https://valkiria.pro): Many ad platforms; every change is a proposal you approve. `read/write` `hosted` `free tier`
- [Windsor.ai](https://windsor.ai/): Queries 350 or more data sources and applies ad changes after confirmation. `read/write` `hosted` `free tier`
- [Zapier MCP](https://zapier.com/mcp): Exposes Zapier app actions, including ad apps, to AI assistants. `read/write` `hosted` `free tier`

## Analytics and store data

### Attribution, call tracking and mobile measurement

- [Adjust MCP](https://help.adjust.com/en/article/adjust-mcp/): Aggregated mobile attribution reporting data. `official` `read` `hosted` `with account`
- [AppsFlyer MCP](https://support.appsflyer.com/marketers/docs/beta-appsflyer-mcp): Beta access to mobile attribution and campaign performance data. `official` `read` `hosted` `with account`
- [CallRail MCP](https://apidocs.callrail.com/): Call and lead data; some tools update records, place calls and send texts. `official` `read/write` `hosted` `with account`
- [Kochava MCP](https://www.kochava.com/product/kochava-mcp-server/): Mobile attribution data and campaigns, with a free account option. `official` `read` `hosted` `free tier`
- [Northbeam MCP](https://docs.northbeam.io/docs/northbeam-mcp): Attribution dashboards in plain language, on every Northbeam plan. `official` `read` `hosted` `paid`
- [pghdma/callrail-mcp](https://github.com/pghdma/callrail-mcp): Community server for the CallRail API, including write tools. `read/write` `MIT` `self-run` `free` `2026-12`
- [Polar MCP](https://www.polaranalytics.com/ai/mcp): Store, ad and email metrics from Polar Analytics. `official` `read` `hosted` `paid`

### Merchant Center and Tag Manager

- [Google Merchant API developer MCP](https://developers.google.com/merchant/api/guides/devdocs-mcp): Coding help with Merchant API docs; for developers, not for store data. `official` `read` `hosted` `with account`
- [kiwoongeom/gmc-mcp](https://github.com/kiwoongeom/gmc-mcp): Merchant Center products, disapprovals, Shopping reports and policy fixes. `read/write` `MIT` `self-run` `free` `2026-11`
- [Stape Google Tag Manager MCP](https://github.com/stape-io/google-tag-manager-mcp-server): Manages Google Tag Manager containers, hosted or run locally. `read/write` `Apache-2.0` `hosted or self-run` `free` `2026-12`

### Search Console

- [ahonn/mcp-server-gsc](https://github.com/ahonn/mcp-server-gsc): Search Console data; read only unless writes are enabled. `read/write` `MIT` `self-run` `free` `2026-11`
- [AminForou/mcp-gsc](https://github.com/AminForou/mcp-gsc): Search Console analysis, read only by default. `read/write` `MIT` `self-run` `free` `2026-12`
- [iannuttall/seo](https://github.com/iannuttall/seo): SEO skill and server using your Search Console, Analytics and crawl data. `read` `Apache-2.0` `self-run` `free` `2026-12`
- [saurabhsharma2u/search-console-mcp](https://github.com/saurabhsharma2u/search-console-mcp): Search Console, Bing Webmaster Tools and analytics; read only at setup. `read/write` `MIT` `self-run` `free` `2026-12`
- [Suganthan-Mohanadasan/Suganthans-GSC-MCP](https://github.com/Suganthan-Mohanadasan/Suganthans-GSC-MCP): Search Console questions and reports, read only by default. `read/write` `Apache-2.0` `self-run` `free` `2026-12`
- [surendranb/google-search-console-mcp](https://github.com/surendranb/google-search-console-mcp): Search performance, sitemaps and indexing checks. `read/write` `MIT` `self-run` `free` `2026-12`

### Stores, CRM and email

- [alex-brecher/shopify-multi-store](https://github.com/alex-brecher/shopify-multi-store): Community server for several Shopify stores, with a read-only mode. `read/write` `MIT` `self-run` `free` `2026-11`
- [GeLi2001/shopify-mcp](https://github.com/GeLi2001/shopify-mcp): Community Shopify server for products, customers and orders, including refunds. `read/write` `MIT` `self-run` `free` `2026-04`
- [HubSpot MCP server](https://developers.hubspot.com/docs/build-with-ai/remote-mcp-server): Reads and writes HubSpot CRM data with OAuth. `official` `read/write` `hosted` `with account`
- [Klaviyo MCP server](https://developers.klaviyo.com/en/docs/connect_to_the_klaviyo_mcp_server): Email and SMS account data and actions, with a read-only setting. `official` `read/write` `hosted` `with account`
- [Mailchimp MCP Server](https://mailchimp.com/integrations/mailchimp-mcp/): Audience, campaign drafts and performance; changes are previewed and confirmed. `official` `read/write` `hosted` `free`
- [Shopify connector for Claude](https://help.shopify.com/en/manual/ai-powered-tools/connecting-ai-tools/shopify-connector-for-claude): Products, orders, customers and discounts; cannot issue refunds; needs paid Claude. `official` `read/write` `hosted` `with account`
- [Stripe MCP](https://docs.stripe.com/mcp): Stripe API and documentation; refunds and money moves need Dashboard confirmation. `official` `read/write` `hosted` `with account`
- [WooCommerce MCP](https://developer.woocommerce.com/docs/features/mcp/): Developer preview that exposes store abilities to AI assistants. `official` `read/write` `self-run` `free`

### Web and product analytics

- [Amplitude MCP Server](https://amplitude.com/docs/amplitude-ai/amplitude-mcp): Reads and writes charts, dashboards, experiments, cohorts and events. `official` `read/write` `hosted` `with account`
- [Google Analytics MCP](https://developers.google.com/analytics/devguides/MCP): Official GA4 reports and account data; writes need an explicit flag. `official` `read/write` `Apache-2.0` `self-run` `free` `2026-12`
- [Microsoft Clarity MCP](https://github.com/microsoft/clarity-mcp-server): Queries Clarity analytics dashboards and session data. `official` `read` `MIT` `self-run` `free` `2026-11`
- [Mixpanel MCP Server](https://docs.mixpanel.com/docs/mcp): Runs analyses, builds dashboards and manages event definitions. `official` `read/write` `hosted` `with account`
- [PostHog MCP](https://posthog.com/docs/model-context-protocol): Product analytics, feature flags, experiments and errors from AI tools. `official` `read/write` `hosted` `with account`
- [surendranb/google-analytics-mcp](https://github.com/surendranb/google-analytics-mcp): Community GA4 server for queries and schema discovery. `read` `MIT` `self-run` `free` `2026-12`

## Creative tools with a server

- [Canva MCP](https://www.canva.dev/solutions/mcp/): Creates, edits and exports Canva designs from AI assistants. `official` `read/write` `hosted` `with account`
- [fal MCP server](https://github.com/fal-ai/fal-mcp): Generates video, images and audio from a large model catalog. `official` `read/write` `MIT` `hosted` `paid` `2026-12`
- [Figma MCP server](https://developers.figma.com/docs/figma-mcp-server/): Reads design context and writes to the Figma canvas. `official` `read/write` `hosted` `with account`
- [Foreplay MCP](https://www.foreplay.co/mcp): Ad library search, swipe files and tracked competitor brands. `official` `read/write` `hosted` `paid`
- [HeyGen MCP](https://developers.heygen.com/docs/mcp/overview): Generates avatar videos; usage draws on your HeyGen credits. `official` `read/write` `hosted` `paid`
- [Higgsfield MCP](https://higgsfield.ai/mcp): Image and video generation from AI chat. `official` `read/write` `hosted` `paid`
- [Photoroom MCP server](https://www.photoroom.com/mcp): Edits product photos into listing images and new scenes. `official` `read/write` `hosted` `paid`
- [Replicate MCP server](https://replicate.com/docs/reference/mcp): Runs image, video and other models on Replicate. `official` `read/write` `hosted` `paid`
- [Runway MCP](https://runway.com/mcp): Generates images and video using your Runway credits. `official` `read/write` `hosted` `paid`
- [ScrapeCreators](https://scrapecreators.com): Public ad library and social post data through an MCP server. `official` `read` `hosted` `paid`
- [Swipekit](https://swipekit.app): Saves ads from ad libraries and uses them in AI chat. `official` `read/write` `hosted` `paid`
- [Synthesia MCP](https://www.synthesia.io/mcp): Creates avatar videos from ChatGPT and Claude. `official` `read/write` `hosted` `free tier`

## Skills and prompt packs for ads

Instructions for an AI agent, not servers. What they can read or change depends on what you connect them to.

- [Ad skills (maintainers' own)](https://github.com/Versaunt/ad-skills): Fifteen read-only skills where tested scripts do the math on plain exports. `MIT` `self-run` `free` `2026-12`
- [adkit/ads-skills](https://github.com/adkit/ads-skills): Claude skills for strategy, campaign structure, targeting, creative and budgets. `MIT` `self-run` `free` `2026-11`
- [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads): Paid media audit and operations skill for Claude Code, read only by default. `MIT` `self-run` `free` `2026-12`
- [boringmarketer/meta-ads-skill](https://github.com/boringmarketer/meta-ads-skill): Teaches a coding agent Meta API setup, campaigns and conversion tracking. `MIT` `self-run` `free` `2026-09`
- [cognyai/claude-code-marketing-skills](https://github.com/cognyai/claude-code-marketing-skills): SEO audits, ad analysis and ad optimization skills for Claude Code. `MIT` `self-run` `free` `2026-12`
- [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills): Marketing skills covering conversion, copy, SEO, analytics and ads. `MIT` `self-run` `free` `2026-12`
- [coupler-io/skills](https://github.com/coupler-io/skills): Marketing, finance and PPC analysis skills using Coupler.io data. `MIT` `self-run` `free` `2026-12`
- [dgtldept/claude-marketing](https://github.com/dgtldept/claude-marketing): Scored skills for Google Ads, Meta Ads, Klaviyo, GA4 and Shopify. `MIT` `self-run` `free` `2026-12`
- [filippkowalski/apple-ads-playbook-skill](https://github.com/filippkowalski/apple-ads-playbook-skill): Apple Ads structure, bidding, brand defense, measurement and audits. `MIT` `self-run` `free` `2026-11`
- [Google Ads API agent skills](https://developers.google.com/google-ads/api/docs/developer-toolkit/agent-skills): Google's skills that help agents work with the Google Ads API. `official` `self-run` `free`
- [Google Ads Copilot](https://github.com/TheMattBerman/google-ads-copilot): Audit and draft workflows over Google's server or CSV exports. `MIT` `self-run` `free` `2026-12`
- [Google Analytics agent skills](https://developers.google.com/analytics/devguides/agent-skills): Google's skills for working with Analytics from AI agents. `official` `self-run` `free`
- [gooseworks-ai/goose-skills](https://github.com/gooseworks-ai/goose-skills): Growth skills and data APIs for ads, social, content and leads. `MIT` `self-run` `free` `2026-11`
- [hyperfx-ai/marketing-skills](https://github.com/hyperfx-ai/marketing-skills): Skills for paid ads, social, SEO, competitor research and creative. `MIT` `self-run` `free` `2026-12`
- [itallstartedwithaidea/google-ads-skills](https://github.com/itallstartedwithaidea/google-ads-skills): Google Ads analysis, audits, careful writes and PPC math. `Apache-2.0` `self-run` `free` `2026-12`
- [ivangfalco/ads-skills](https://github.com/ivangfalco/ads-skills): LinkedIn, Meta and Google Ads strategy files and API scripts. `MIT + Commons Clause (not OSI open source)` `self-run` `free` `2026-07`
- [mathiaschu/meta-ads-analyzer](https://github.com/mathiaschu/meta-ads-analyzer): Meta campaign analysis skill covering learning phase and breakdown effects. `MIT` `self-run` `free` `2026-02`
- [nospicyplease/amazon-ppc-advanced-skills](https://github.com/nospicyplease/amazon-ppc-advanced-skills): Finds wasted Amazon Ads spend and recommends bid and budget changes. `MIT` `self-run` `free` `2026-12`
- [NotFair plugin (toprank)](https://github.com/nowork-studio/toprank): SEO and ad account skills with read-only review before changes. `MIT` `self-run` `free` `2026-12`
- [Ryze marketing engineering skills](https://github.com/Ryze-AI-Adgent/marketing-engineering-skills): Marketing skills for Claude; analysis skills are read only. `no license` `self-run` `free` `2026-12`
- [soyenriquerocha/claude-ads](https://github.com/soyenriquerocha/claude-ads): Multi-platform ad audit and optimization skill for Claude Code. `MIT` `self-run` `free` `2026-12`
- [zubair-trabzada/ai-ads-claude](https://github.com/zubair-trabzada/ai-ads-claude): Builds ad strategies and platform-specific copy in Claude Code. `MIT` `self-run` `free` `2026-04`

## Safety reading

- [ChatGPT: custom MCP servers](https://developers.openai.com/api/docs/guides/developer-mode): OpenAI's guide, including risks and confirmation of write actions.
- [Claude Code permissions](https://code.claude.com/docs/en/permissions): How to allow, ask or deny individual MCP tools.
- [Claude custom connectors](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp): Adding, permitting and removing remote servers in Claude.
- [Google Account third-party connections](https://support.google.com/accounts/answer/13533235): Review and remove apps linked to your Google Account.
- [Google Ads account access levels](https://support.google.com/google-ads/answer/6372672): Give a user read-only or limited access, and remove it.
- [MCP security best practices](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices): Protocol guidance on tokens, sessions and confused deputy attacks.
- [Meta Ads MCP permissions](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-get-started): Which permissions grant read or write access.
- [OWASP LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): How text the model reads can change what it does.
- [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10): Common security risks in MCP systems.
- [Snyk Agent Scan](https://github.com/snyk/agent-scan): Open-source scanner for agents, MCP servers and skills. `Apache-2.0`
- [The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/): Why private data, untrusted content and outbound access are risky together.
- [Tool poisoning attacks](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks): Hidden instructions in tool descriptions, with examples.

## License

[CC0 1.0](LICENSE). Product names and trademarks belong to their owners.
