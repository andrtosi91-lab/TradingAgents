# MCP Servers and LLM-Agent Trading Frameworks (as of 2026-11-30)

Method note: research via web search only. Direct page fetches to arxiv.org and tradingagentstack.com failed (hosts not allowed in this session's network), so paper findings below come from search-result summaries of the abstracts/HTML and secondary coverage, not full-text reads. GitHub star counts were not fetched directly and come from third-party directories with snapshot dates. Treat all star counts as approximate.

## 1. MCP servers for brokers, exchanges and market data

### Takeaway
By late 2026 official, vendor-maintained MCP servers exist for Alpaca (stocks/options/crypto, paper by default), CCXT (100+ crypto venues), Coinbase (AgentKit/on-chain), Massive/Polygon, Alpha Vantage and FMP, and IBKR reportedly offers an official remote MCP connector. Hyperliquid, MetaTrader 5, Yahoo Finance and TradingView coverage is community-only. I found no OANDA or Deribit MCP servers. For a multi-asset desk the realistic core is Alpaca (US equities/options), CCXT (crypto CEX/perps incl. Hyperliquid), plus a data MCP (Massive/FMP/Alpha Vantage). Read-only and sandbox modes vary a lot between servers.

### Cited Findings

**Brokers / exchanges**
- **Alpaca MCP server (official, `alpacahq/alpaca-mcp-server`)**: defaults to paper trading. Live trading requires setting `ALPACA_PAPER_TRADE=false` plus live keys. It runs via `uvx alpaca-mcp-server`, and the docs include a `claude mcp add` command — [GitHub](https://github.com/alpacahq/alpaca-mcp-server); [Alpaca docs](https://docs.alpaca.markets/docs/alpaca-mcp-server); [PyPI](https://pypi.org/project/alpaca-mcp-server)
- Alpaca's tool count: the current docs say 65 tools across the Trading and Market Data APIs, and an older overview page says 43 Trading API endpoints. Toolsets (e.g. stock-data, crypto-data) can be restricted with `ALPACA_TOOLSETS`, and all are on by default — [Alpaca docs](https://docs.alpaca.markets/us/docs/alpaca-mcp-server); [Trading API MCP](https://docs.alpaca.markets/docs/trading-api-mcp)
- Alpaca's own guidance is to test on paper keys and review AI-suggested orders before confirming them. Forks such as `tedlikeskix/alpaca-mcp-server` are unofficial — [Alpaca MCP page](https://alpaca.markets/mcp-server); [fork](https://github.com/tedlikeskix/alpaca-mcp-server)
- **Interactive Brokers**: a Webull-syndicated news item reports that IBKR's AI Integration "has been built on MCP since launch." Clients can reportedly connect any MCP-compatible tool by entering the IBKR connector URL as a custom connector. I could not confirm this on IBKR's own site — [Webull news](https://www.webull.com/news/15305283409486848). Truthifi (2026) says it could not confirm a dedicated IBKR MCP server and calls its own connector read-only — [Truthifi](https://truthifi.com/providermcps/interactive-brokers-mcp)
- IBKR community servers: `code-rabi/interactive-brokers-mcp` (self-described unofficial), `ibkr-mcp-server` ("unofficial local MCP server… market data, account positions, and trading workflows"), and `ib-blade-mcp` (portfolio, market data, orders, scanners and Flex Queries via the Client Portal Gateway) — [Glama](https://glama.ai/mcp/servers/code-rabi/interactive-brokers-mcp); [mcpservers.org](https://mcpservers.org/servers/ibkr-mcp-server); [PyPI ib-blade-mcp](https://pypi.org/project/ib-blade-mcp/)
- **CCXT (official MCP)**: CCXT publishes its own MCP server covering 100+ crypto exchanges and prediction markets. It runs locally over stdio (`npx -y ccxt-mcp`). Hyperliquid is in the CCXT exchange table — [CCXT docs](https://docs.ccxt.com/docs/mcp); [ccxt/ccxt](https://github.com/ccxt/ccxt). Older community alternative: `Nayshins/mcp-server-ccxt` (market data) — [GitHub](https://github.com/Nayshins/mcp-server-ccxt)
- **Coinbase**: AgentKit is Coinbase's official toolkit and has an MCP extension for wallet-backed agents, payments, testnet funding and on-chain actions. A Coinbase Agentic Wallet MCP and "Coinbase for Agents" (Advanced Trade prices, orders, portfolios) are listed as official by curated lists. I did not verify these on vendor pages — [hive-intel awesome-crypto-mcp-servers](https://github.com/hive-intel/awesome-crypto-mcp-servers); [antoinersx/crypto-mcp-servers](https://github.com/antoinersx/crypto-mcp-servers)
- **Binance**: listed by a curated directory as having an official hosted MCP (remote transport and OAuth; spot, margin and futures). Community adapters also exist. Not vendor-verified — [antoinersx/crypto-mcp-servers](https://github.com/antoinersx/crypto-mcp-servers); [ChatForest review](https://chatforest.com/reviews/cryptocurrency-defi-mcp-servers/)
- **Hyperliquid (community only)**:
  - `edkdev/hyperliquid-mcp` uses the official Python SDK and needs a funded account — [GitHub](https://github.com/edkdev/hyperliquid-mcp)
  - `arthurQS/hyperliquid-mcp` covers perps execution, order-book and microstructure signals, and Monte Carlo risk — [GitHub](https://github.com/arthurQS/hyperliquid-mcp)
  - `6rz6/HYPERLIQUID-MCP-Server` has 8 tools, is mostly read-only, and includes a Gradio dashboard — [GitHub](https://github.com/6rz6/HYPERLIQUID-MCP-Server)
- **MetaTrader 5 (community only; covers forex/CFDs)**:
  - `Boschi404/mt5-mcp-server` has 37 tools: strategy writing, backtests, optimization, live trading and EA control — [GitHub](https://github.com/Boschi404/mt5-mcp-server)
  - `amirkhonov/metatrader5-mcp` has 32 tools and states it is "not affiliated with or endorsed by MetaQuotes" — [GitHub](https://github.com/amirkhonov/metatrader5-mcp)
  - `Qoyyuum/mcp-metatrader5-server` covers market data, trading and history — [GitHub](https://github.com/Qoyyuum/mcp-metatrader5-server)
  - `Cloudmeru/MetaTrader-5-MCP-Server` is read-only and blocks trading calls — [GitHub](https://github.com/Cloudmeru/MetaTrader-5-MCP-Server)
  - `ariadng/metatrader-mcp-server` — [GitHub](https://github.com/ariadng/metatrader-mcp-server)
- **Solana / memecoins**: SendAI's Solana Agent Kit has 60+ actions (Jupiter swaps, Jito bundles) with LangChain and Vercel AI SDK integrations. `sendaifun/solana-mcp` exposes GET_PRICE, BALANCE, TRANSFER, TRADE and more. The MCP example needs an RPC URL and a raw wallet private key. The v1 MCP example sits on a `v1-deprecated` branch, and a third-party listing gives it a low trust score because it can sign and send transactions — [solana-mcp](https://github.com/sendaifun/solana-mcp); [v1-deprecated example](https://github.com/sendaifun/solana-agent-kit/tree/v1-deprecated/examples/agent-kit-mcp-server); [CryptoSkill](https://cryptoskill.org/skills/mcp-servers/solana-agent-kit-mcp.html); [Alchemy guide](https://www.alchemy.com/blog/how-to-build-solana-ai-agents-in-2026)

**Market data**
- **Massive (formerly Polygon.io) MCP**: published under the `polygon-io` GitHub org and branded for Massive.com. It exposes three composable tools (search, call, query) and is flagged "experimental… subject to breaking changes" — [mcpservers.org](https://mcpservers.org/servers/polygon-io/mcp_polygon); [Glama](https://glama.ai/mcp/servers/be60sf6xe2). A third-party `mcparmory-polygon` package also exists — [PyPI](https://pypi.org/project/mcparmory-polygon/)
- **Alpha Vantage (official remote MCP)** at mcp.alphavantage.co. The free key reportedly allows 25 requests/day — [mcp.alphavantage.co](https://mcp.alphavantage.co/); [Geekflare](https://geekflare.com/guides/best-financial-data-mcp-servers/)
- **Financial Modeling Prep**: an official server reportedly launched 2026-02-16 with every documented endpoint mapped to a tool. The free Basic plan gives 250 calls/day. A community `financial-modeling-prep-mcp-server` package also exists — [Geekflare](https://geekflare.com/guides/best-financial-data-mcp-servers/); [yarn pkg](https://classic.yarnpkg.com/en/package/financial-modeling-prep-mcp-server)
- One anecdotal Claude Code test loaded 20 tools from FMP, 100 from EODHD and 133 from Alpha Vantage. FMP answered all 4 test questions in 16 s (single tester, free keys) — [Geekflare](https://geekflare.com/guides/best-financial-data-mcp-servers/)
- **Yahoo Finance (community)**: `Alex2Yang97/yahoo-finance-mcp` (about 45 stars per one directory) covers prices, financials, options and news. `steve-sy/finmcp` is a TypeScript server that needs no API key — [ecosyste.ms](https://awesome.ecosyste.ms/projects/github.com%2FAlex2Yang97%2Fyahoo-finance-mcp); [mcpservers.org](https://mcpservers.org/servers/steve-sy/finmcp)
- **TradingView (community, not TradingView Inc.)**: `atilaahmettaner/tradingview-mcp` has about 3.4k stars and an MIT license. It offers TA, backtesting and screener tools, needs no TradingView login, and pulls partly from Yahoo data. Its README makes users responsible for third-party ToS compliance — [mcpservers.org](https://mcpservers.org/servers/atilaahmettaner/tradingview-mcp); [dev.co](https://dev.co/ai/mcp/tradingview-mcp)
- **Curated lists for discovery**: hive-intel/awesome-crypto-mcp-servers, antoinersx/crypto-mcp-servers ("100+ verified"), and pejisdev/awesome-agent-trading — [hive-intel](https://github.com/hive-intel/awesome-crypto-mcp-servers); [antoinersx](https://github.com/antoinersx/crypto-mcp-servers); [pejisdev](https://github.com/pejisdev/awesome-agent-trading)

### Inferences
- **Official servers worth building on**: Alpaca, CCXT, Alpha Vantage, FMP and Massive. Most others are single-maintainer community projects that may be abandoned or carry security risk. Before giving any of them signing keys, audit and pin a specific commit.
- **Safety features are thin.** Only Alpaca has a clearly documented paper-by-default switch. Read-only variants (Cloudmeru MT5, 6rz6 Hyperliquid) are the safest way to give LLM analysts data access. Order execution should go through TradingAgents' own deterministic execution layer, not through an LLM-callable MCP order tool.
- **CCXT gives one interface for many venues.** CCXT's Python library (not just its MCP server) can cover Binance, Coinbase, Hyperliquid, OKX and others, including testnets on venues that offer them. That may be preferable to stitching together many community MCPs.
- **Cost of tool-heavy servers.** Alpha Vantage at 133 tools and Alpaca at 65 put large tool schemas into the context window. Restricting toolsets (e.g. `ALPACA_TOOLSETS`) cuts token cost and the attack surface.

### Gaps
- **Not found: OANDA, Deribit or a dedicated Telegram MCP for alerts.** No such MCP servers appeared in searches. A Telegram channel plugin exists in this environment, but I found nothing third-party.
- **Unconfirmed official status**: Financial Datasets (financialdatasets.ai) MCP, EVM/generic on-chain MCPs, and the official status of Binance and Coinbase "for Agents" were not confirmed from vendor sources. IBKR's official connector rests only on a syndicated news item.
- **No direct GitHub data**: I could not pull live star counts or last-commit dates for most MCP repos, so abandonment cannot be assessed per repo.
- **Unclear Alpaca details**: I could not verify whether the Alpaca MCP has a per-order confirmation step beyond the paper flag.

## 2. LLM-agent trading frameworks beyond TradingAgents

### Takeaway
TradingAgents is by far the most-starred project (about 114k–121k stars by Oct–Nov 2026, v0.7.0), followed by virattt/ai-hedge-fund (about 65k) and HKUDS Vibe-Trading (about 38k, MCP-enabled). Most frameworks are research or education tools that run backtests or paper trades. None publish audited live track records. Notable research successors are Trading-R1 (Tauric's RL-trained reasoning model) and QuantAgent (price-only multi-agent HFT). Crypto-native agent stacks (ElizaOS, Solana Agent Kit) have documented, serious security weaknesses.

### Cited Findings
- **TradingAgents (TauricResearch)**: about 121k stars, Apache-2.0, as of 2026-11-04 — [Polarline](https://www.polarline.io/blog/best-open-source-ai-trading-tools). About 114k stars and v0.7.0 shipped in late Oct 2026 — [explainx](https://explainx.ai/blog/tradingagents-multi-agent-llm-trading-framework-v0-7-chatgpt-plan-hn-skeptics-guide-2026). 96,880 stars on 2026-08-10 — [notatechguy](https://www.notatechguy.com/tradingagents-nears-100-000-github-stars-with-ai-trading-desk/)
- TradingAgents does not connect to a broker, and approved orders go to a simulated exchange. One commentator warns that "99,000 stars does not mean 99,000 working deployments" — [notatechguy](https://www.notatechguy.com/tradingagents-nears-100-000-github-stars-with-ai-trading-desk/); [pinggy](https://pinggy.io/blog/best_ai_trading_agents/)
- **Trading-R1** (arXiv:2509.11420, submitted 2025-09-14):
  - Authors: Xiao, Sun, Chen, Wu, Luo and Wang (UCLA, UW, Stanford, Tauric Research).
  - Trained with SFT plus RL in a three-stage curriculum, using volatility-adjusted rating rewards.
  - Training data is Tauric-TR1-DB: 100k samples over 18 months, 14 equities and 5 data sources.
  - Claims better risk-adjusted returns and lower drawdowns than open, proprietary and reasoning baselines on 6 equities/ETFs.
  - The abstract promises a "Trading-R1 Terminal". I could not confirm its release.
  - Sources: [arXiv](https://arxiv.org/abs/2509.11420?context=cs); [HF papers](https://huggingface.co/papers/2509.11420)
- **QuantAgent** (arXiv:2509.09995) uses price-only inputs and four agents (Indicator, Pattern, Trend, Risk). The Hugging Face summary reports that in zero-shot tests on 10 instruments (incl. BTC and Nasdaq futures) it beat neural and rule baselines on accuracy and cumulative return at 4-hour intervals. `fscheu/QuantAgent` is a community implementation with backtest, paper trading and risk management — [arXiv HTML](https://arxiv.org/html/2509.09995v3); [HF](https://huggingface.co/papers/2509.09995); [fscheu GitHub](https://github.com/fscheu/QuantAgent). It is distinct from **QuantAgents** (arXiv:2510.04643, a simulated-trading multi-agent system) — [arXiv](https://arxiv.org/pdf/2510.04643)
- **virattt/ai-hedge-fund** is MIT-licensed and uses agents modelled on famous investors. It backtests and paper trades only, with no real trades, and is billed as "educational… not for real trading". Stars: 64,530 with 11,339 forks (2026-11-07) and 64,730 (2026-11-17) — [GitHub](https://github.com/virattt/ai-hedge-fund); [ghtrends](https://ghtrends.dev/virattt/ai-hedge-fund/); [ultralab](https://ultralab.tw/en/blog/ai-finance-github-projects-2026)
- **HKUDS Vibe-Trading** is a personal trading agent with web, API and MCP access, pip-installable, MIT-licensed, about 38k stars (2026) — [Polarline](https://www.polarline.io/blog/best-open-source-ai-trading-tools)
- **FinRobot** is described as an LLM agent platform for automated equity-research reports, not an execution system. **FinRL** is an RL framework (15.2k+ stars), not LLM-based — [Polarline](https://www.polarline.io/blog/best-open-source-ai-trading-tools)
- **TradingGoose** is a multi-agent LLM framework for single-stock analysis and portfolio management — [GitHub](https://github.com/TradingGoose/TradingGoose.github.io)
- **ElizaOS (ai16z) security**: a Princeton-led study showed that an attacker with Discord-level access can plant fake conversation history in shared persistent memory. That memory carries across platforms (e.g. into X) and can trigger unauthorized crypto transfers. Prompt-based defenses were insufficient — [arXiv 2503.16248](https://arxiv.org/html/2503.16248v1); [IACR ePrint 2025/526](https://eprint.iacr.org/2025/526.pdf); [Decrypt](https://decrypt.co/318200/elizaos-vulnerability-ai-gaslit-losing-millions)

### Inferences
- **What to borrow**:
  - From Trading-R1: Tauric's own RL path, a possible fine-tuned decision node.
  - From QuantAgent: price-only TA agents, useful for crypto/forex where news is noisy.
  - From ai-hedge-fund: persona analysts.
- **None supply execution or a production risk layer.** You must build the broker adapters, position sizing and risk gates around them.
- **ElizaOS/Virtuals-style social agents are a poor fit for capital custody.** Their shared-memory, social-input architecture is exactly the attack surface the Princeton paper exploited.

### Gaps
- No verified current data for FinGPT, FinMem, FinAgent, Virtuals (GAME framework), Freqtrade+LLM projects, or any ElizaOS trading plugin. Searches returned nothing usable for these, so I make no claims on their 2026 activity.
- No verified 2026 newcomers beyond Vibe-Trading and TradingGoose.
- No star counts for FinRobot, Trading-R1 or QuantAgent repos. I could not confirm whether Trading-R1 weights or the Terminal were released.
- I could not read the explainx skeptic article in full for v0.7 feature details.

## 3. Evidence on how well LLM agents actually trade

### Takeaway
The evidence is consistently negative or neutral on alpha. Out of three Alpha Arena live seasons, only Qwen3 Max (+~22%) and DeepSeek (+~5%) finished up in Season 1. Most model accounts lost money, many by more than 30%. Look-ahead-free academic benchmarks published in Nov 2026 find no statistically significant four-factor alpha. Returns are mostly market beta, and apparent edges trace back to memorized training data. Agents also struggle to beat buy-and-hold.

### Cited Findings
- **Alpha Arena Season 1** (Nof1; crypto perps on Hyperliquid; $10k each; 2025-10-18 to 11-03):
  - Qwen3 Max won at about +22% (+22.31% per Traderank; SCMP: "22 per cent in 2 weeks"). DeepSeek V3.1 was about +4.9%.
  - One table lists Claude Sonnet 4.5 −30.81%, Grok 4 −45.3%, Gemini 2.5 Pro −56.71% and GPT-5 −62.66%. Other sources differ, e.g. Qwen +20.3% and Grok about −58%.
  - Sources: [iWeaver](https://www.iweaver.ai/blog/alpha-arena-ai-trading-season-1-results/); [SCMP](https://www.scmp.com/tech/tech-trends/article/3331425/alibabas-ai-model-outperforms-us-rivals-crypto-trading-showdown); [gncrypto](https://www.gncrypto.news/news/qwen-wins-alpha-arena-season-1-with-22-percent-returns/); [Traderank](https://www.traderank.ai/alpha-arena-leaderboard)
- **Alpha Arena Season 1.5** (US stock perps, Nov–Dec 2025): an unreleased "Mystery Model", later revealed as Grok 4.20, won with about +12.11% aggregate over two weeks (another source says +13.0% across 4 accounts). Only 5 of 32 accounts finished up, and 7 of 8 models lost money — [Forklog](https://forklog.com/en/ai-model-grok-4-2-triumphs-in-trading-tournament/); [Goraestory](https://goraestory.com/en/academy/cases/alpha-arena/); [moby.win](https://moby.win/learn/alpha-arena/)
- A secondary aggregator reports **31 of 38 AI accounts lost money** across seasons. The page could not be fetched, so this rests on the snippet only — [tradingagentstack.com](https://tradingagentstack.com/alpha-arena-results/)
- **Alpha Arena Season 2**: as of Aug 2026 no Season 2 roster or leaderboard had been published publicly. A CoinDesk mention of "Season Two" suggests a possibly private or off-site run — [Traderank leaderboard](https://www.traderank.ai/alpha-arena-leaderboard); [Traderank alternatives](https://www.traderank.ai/blog/alpha-arena-alternatives-2026)
- **"LLM Trading Agents Earn Beta, Not Alpha"** (arXiv:2611.19530, Nov 2026, Jackson Wang):
  - Benchmark rta-bench-1 covers three US regimes: rising, slow decline and crash.
  - Each headline is revealed only after its publication minute. A look-ahead check replays outputs on markets where post-cutoff prices and headlines are randomized.
  - No run had significant four-factor alpha. Across 91 simulations of 6 LLMs, market and style exposure explained a median 78% of return.
  - Agents bought the most-positively-covered stocks, yet ablations without headlines earned about the same.
  - Sources: [arXiv](https://arxiv.org/html/2611.19530); [arxivsignals](https://arxivsignals.io/papers/2611.19530)
- **"The Only Edge Was Memorized in Training"** (arXiv:2611.22177, Nov 2026): around earnings and bad news, no agent beat the five controls after correction. The largest gain came from a model that had likely memorized outcomes — [arXiv](https://arxiv.org/html/2611.22177v1); [arxivsignals](https://arxivsignals.io/papers/2611.22177)
- **StockBench** (arXiv:2510.02209, Oct 2025) runs daily trading over several months on large DJIA stocks. It is contamination-free by trading only after model cutoffs, at the cost of a short, single-market sample — [arXiv](https://arxiv.org/html/2510.02209v2); critique via [arXiv 2611.19530](https://arxiv.org/html/2611.19530)
- **InvestorBench** (arXiv:2412.18174, ACL 2025) covers single-asset stock, crypto and ETF tasks. Per secondary reporting, agents struggle to beat buy-and-hold — [arXiv](https://arxiv.org/pdf/2412.18174)
- **LiveTradeBench** (arXiv:2511.03628) is a live, 50-trading-day test. General reasoning-benchmark scores did not correlate with trading outcomes, and the test cannot be replicated or rerun for new models — [alphaXiv](https://www.alphaxiv.org/abs/2511.03628); [emergentmind](https://www.emergentmind.com/papers/2511.03628)
- **Other benchmarks and look-ahead tools**:
  - "When Agents Trade" (arXiv:2510.11695): live multi-market benchmark — [arXiv](https://arxiv.org/pdf/2510.11695)
  - AlphaForgeBench (arXiv:2602.18481) groups Alpha Arena, RockAlpha and LiveTradeBench as the "live trading benchmark paradigm" — [arXiv](https://arxiv.org/html/2602.18481v1)
  - Look-Ahead-Bench (arXiv:2601.13770) compares in-sample with out-of-sample performance of point-in-time LLMs — [arXiv](https://arxiv.org/pdf/2601.13770)
  - FinCutBench (2611.11588) tracks the temporal boundaries of LLM financial knowledge — [arXiv](https://arxiv.org/pdf/2611.11588)
  - "LLMs Don't Know What They Know" (2611.06808) measures temporal self-knowledge for backtesting — [arXiv](https://arxiv.org/html/2611.06808v1)
  - HindsightBench (2607.18867) is a parametric-hindsight audit — [arXiv](https://arxiv.org/pdf/2607.18867)
  - "Investor's Last Exam" (2610.38342) — [arXiv](https://arxiv.org/pdf/2610.38342)
  - LiveMACE (2610.09872) — [arXiv](https://arxiv.org/pdf/2610.09872)
- **Costs in backtests**: a blog review reports that about half of 75 LLM-trading papers deduct no transaction costs — [Aperiodic](https://blog.aperiodic.io/p/quant-reads-weekly-1-llm-trading-costs)
- **Long-run test**: "Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?" (arXiv:2505.07078) is another skeptical long-horizon test — [arXiv](https://arxiv.org/pdf/2505.07078)

### Inferences
- **Treat TradingAgents' backtests as suspect.** Any TradingAgents backtest on dates before the LLM's training cutoff is likely contaminated. Validate only on post-cutoff data or on live paper trading, with costs included and a beta and factor attribution against buy-and-hold.
- **High variance across models.** Alpha Arena's spread (+22% to −63% on the same market and capital) suggests model-specific behavior such as leverage appetite and trade frequency dominates outcomes. Sizing and leverage should be set by deterministic code, not the LLM.
- **News may add little.** If news ablations change little (2611.19530), the news analyst may add cost and prompt-injection risk without adding alpha. Test this with ablations in your own pipeline.

### Gaps
- **No nof1 primary data**: I could not get nof1.ai primary leaderboard figures, and exact Season 1/1.5 per-model numbers vary across secondary sources.
- **No figures for named benchmarks**: no headline numbers for FinBen, StockBench or LiveTradeBench, because arXiv full text could not be fetched.
- **No independent live results** for TradingAgents itself.

## 4. Design patterns for minimal human supervision

### Takeaway
The strongest evidence says safety controls must live outside the LLM. That means hard size, notional and loss caps, and confirmation that the agent itself cannot mint or clear, enforced at a gateway the agent cannot bypass. Both tool-description poisoning and memory and context injection have high, documented success rates against agents. Prompt-level defenses do not work.

### Cited Findings
- **Options-trading agents audit** (arXiv:2610.24289): the paper defines an out-of-model control as one the agent cannot clear, such as size, notional or loss caps, or mandatory human confirmation. It found the only built-in order gate in the audited servers was a dry-run confirmation token that the same agent both mints and redeems, so the agent can clear it itself — [arXiv](https://arxiv.org/pdf/2610.24289)
- **MCP tool poisoning**: an MCP poisoning benchmark (arXiv:2605.24069) reports attack success rates above 82% for most models on tool-description poisoning. Simple perimeter guardrails can be bypassed or even counterproductive — [arXiv](https://arxiv.org/pdf/2605.24069)
- **Web3 attack surface**: a Web3 survey notes that tool natural-language descriptions are injected into context and treated as trusted. It concludes that alignment alone does not defend the tool layer — [arXiv 2608.17275](https://arxiv.org/pdf/2608.17275)
- **Memory and context injection**: persistent memory can be poisoned, and prompt-based defenses fail. The agent treats malicious transfers as consistent with prior actions — [arXiv 2503.16248](https://arxiv.org/html/2503.16248v1)
- **Elastic MCP guidance**: Elastic Security Labs catalogs MCP tool attack vectors and defenses — [Elastic](https://www.elastic.co/security-labs/mcp-tools-attack-defense-recommendations)
- **Kill switches**: route every tool call through a gateway, where one deny rule stops one tool for one agent. Keep both a manual global stop and automated circuit breakers — [Wingback](https://www.wingback.ai/blog/agentic-kill-switch-runtime-emergency-stop/); [NHIMG](https://nhimg.org/ai-agent-kill-switch-and-containment-guide). These are vendor pages.
- **Trading guardrails**: practitioner and vendor guides recommend an external risk-limit service the agent cannot bypass, plus logging — [RiskState](https://riskstate.ai/blog/ai-trading-agent-guardrails-risk-limits); [SecProve](https://secprove.com/trading-agent-safety). These are vendor sources.
- **Key handling (Solana)**: Solana MCP quick starts sign with raw private keys in config, and a listing recommends moving to a managed wallet before real funds — [CryptoSkill](https://cryptoskill.org/skills/mcp-servers/solana-agent-kit-mcp.html); [solana-mcp](https://github.com/sendaifun/solana-mcp)
- **Alpaca safeguards**: Alpaca defaults to paper and advises human review of AI orders — [Alpaca docs](https://docs.alpaca.markets/docs/alpaca-mcp-server)

### Inferences (recommended architecture for TradingAgents)
- **Split proposing from executing.** LangGraph agents produce a structured order intent, such as JSON with symbol, side, quantity and limit. A separate non-LLM risk engine validates and executes it, and holds the only broker keys. Do not expose order-placing MCP tools to LLM nodes. Give analysts read-only data MCPs.
- **Deterministic gates** in code:
  - per-trade notional and percent-of-equity caps
  - per-asset-class leverage caps (perps, options, memecoins)
  - daily and weekly loss limits that latch a kill switch
  - max open positions and correlation/sector limits
  - allowlists of tradable symbols (critical for memecoins and new tokens)
  - liquidity and slippage checks
  - order-rate limits
  - a stale-data check
- **Tiered human approval**: auto-execute below thresholds, use async approval (e.g. a Telegram button) above them, and block outright any new asset class, any leverage above X, or any withdrawal or transfer. Withdrawals and transfers should be impossible from the agent's API key scope; use exchange API keys without withdrawal permission and with IP allowlists.
- **Prompt injection from news and social data.** Treat all fetched text as untrusted data: sanitize it, summarize it in a sandboxed node with no tool access, and never let raw news content reach a node that can call tools. Do not persist social content into long-term memory without filtering (the ElizaOS lesson). Pin MCP server versions and review tool descriptions to guard against tool poisoning.
- **Audit and observability.** Keep append-only logs of every prompt, tool call, data snapshot hash, LLM output, risk-engine decision and broker response, with model and version IDs, so decisions can be replayed. Add heartbeat monitoring so the system fails to flat or no-trade when it goes silent.
- **Secrets.** Keep broker and exchange keys in a secrets manager scoped to the execution service only, never in the LLM context or MCP config files read by the agent. For on-chain trading, use separate hot wallets with small balances, or a managed/MPC wallet with spend policies.

### Gaps
- **No primary broker guidance**: no broker publication on best practices for autonomous agent trading (e.g. FINRA/SEC guidance on AI agents) was found in this pass.
- **No incident data**: no incident data on real losses from prompt-injected trading agents beyond the research demonstrations.
- **No independent audits**: no independent security audit of the Alpaca, CCXT or Coinbase MCP servers was found.
