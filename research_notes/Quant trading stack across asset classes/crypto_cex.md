# Quant Trading Stack for Centralized-Exchange Crypto (Spot + Perpetuals) for an LLM-Driven Python Desk

Research date: 2026-11-30. Method note: the GitHub REST API was not reachable from this session, and several news and academic hosts (arxiv.org, forklog.com, theblock.co, spaziocrypto.com) were blocked by the session's network allowlist. GitHub figures below come from fetching each repo's public page (star counts are approximate, as shown on the page). Release dates and last-commit dates were not visible on those pages. Some academic and news claims rely on search-result summaries rather than full-text reads, and are flagged where that matters.

## 1. Open-source frameworks: which are most used and maintained, and how they compare

### Takeaway
For a Python LangGraph desk, the practical split is: **CCXT** for unified exchange connectivity (MIT, about 45k stars, 105 exchanges); **NautilusTrader** for high-fidelity, event-driven backtesting and live trading on the same code path (LGPL-3.0, about 32k stars, Rust core, stable adapters for Binance, Bybit, OKX, Coinbase, Kraken, Hyperliquid and dYdX); **Freqtrade** for the fastest route to a full bot with ML (FreqAI) and dry-run (about 57k stars, the most-starred project here); and **Hummingbot** for market making and arbitrage (Apache-2.0, about 21k stars, now ships an LLM harness called "Condor"). vectorbt is a research and backtesting tool with no live trading, and its license restricts commercial resale. backtrader shows no sign of active maintenance and no crypto live trading. LEAN is strong but Docker- and C#-centric.

### Cited Findings
**CCXT**
- About 45.0k stars and 9.0k forks, MIT license, 102,497 commits on master. Supports "105 cryptocurrency exchange markets" plus prediction markets (Polymarket, Kalshi, Hyperliquid, Limitless, Myriad). Available in JS, TS, Python, C#, PHP, Go, Java and Rust. Implements both REST and WebSocket APIs through the "CCXT Pro" column/manual — [GitHub ccxt/ccxt](https://github.com/ccxt/ccxt)
- CCXT publishes its own comparison against Tardis.dev: CCXT is a connectivity library, Tardis is a historical tick-data vendor — [CCXT docs: CCXT vs Tardis.dev](https://docs.ccxt.com/docs/comparisons/ccxt-vs-tardis)

**Freqtrade (incl. FreqAI)**
- About 57.4k stars, 11.8k forks, 786 watchers. Requires Python 3.12+ — [GitHub freqtrade/freqtrade](https://github.com/freqtrade/freqtrade)
- Officially supported spot exchanges: Binance, BingX, Bitget, Bybit EU, Bybit, Gate EU, Gate, HTX, Hyperliquid, Kraken, MyOKX and OKX. Futures: Binance, Bitget, Bybit, Gate, Hyperliquid, Kraken and OKX. Community-tested: Bitvavo and KuCoin. Built on CCXT, but other CCXT exchanges are "not guaranteed" — [GitHub freqtrade/freqtrade](https://github.com/freqtrade/freqtrade)
- FreqAI is "adaptive prediction modeling" that lets a strategy self-train on the market with ML. Other features: ML-based hyperparameter optimisation (hyperopt), dry-run mode, backtesting, Telegram and web-UI control, SQLite persistence — [GitHub freqtrade/freqtrade](https://github.com/freqtrade/freqtrade)

**Hummingbot**
- About 21.4k stars, 5.2k forks, Apache-2.0, 28,234 commits — [GitHub hummingbot/hummingbot](https://github.com/hummingbot/hummingbot)
- CEX connectors (spot and perp): Binance, Bitget, Gate.io, KuCoin, OKX, Backpack, Bybit, Kraken, Coinbase (spot). DEX CLOB connectors: Hyperliquid, Derive, dYdX (perp), Injective. AMM connectors include Uniswap, Jupiter, Raydium, Meteora and Orca — [GitHub hummingbot/hummingbot](https://github.com/hummingbot/hummingbot)
- Strategy primitives: pure market making and Avellaneda market making, cross-exchange market making (XEMM), and arbitrage. "V2 controllers" are reusable strategies whose configs "can be backtested, deployed, and tuned live while running." Executors cover position, DCA, grid, arbitrage, XEMM, TWAP and LP — [GitHub hummingbot/hummingbot](https://github.com/hummingbot/hummingbot)
- **Condor**, an AI harness that "connects LLM-powered decision-making to deterministic trade execution via the Hummingbot API". The `hbot` CLI can run non-interactively "in scripts or agent workflows" — [GitHub hummingbot/hummingbot](https://github.com/hummingbot/hummingbot)

**NautilusTrader**
- About 31.9k stars, 4.4k forks, LGPL-3.0, 22,752 commits on `develop`. Rust core, with Python as the "control plane for strategy logic, configuration, and orchestration" (PyO3 bindings) — [GitHub nautechsystems/nautilus_trader](https://github.com/nautechsystems/nautilus_trader)
- Integrations marked **stable**: Binance, Bybit, OKX, Coinbase, Kraken (CEX); Hyperliquid and dYdX (DEX). Other integrations listed: Deribit, Derive, Lighter, AX, Kalshi (beta), Polymarket, Interactive Brokers, Betfair, plus data providers — [GitHub nautechsystems/nautilus_trader](https://github.com/nautechsystems/nautilus_trader)
- **Version caveat:** v2 (Rust-native runtime) is in release candidate (`2.0.0rcN`, install with `pip install -U nautilus_trader --pre`). Stable PyPI is still on the 1.x line, and the v1 API differs from the v2 docs. Wheels support Python 3.13–3.15 and need glibc 2.35+ on Linux — [GitHub nautechsystems/nautilus_trader](https://github.com/nautechsystems/nautilus_trader)

**Jesse**
- About 8.9k stars, 1.3k forks, MIT license. Live and paper trading with Telegram, Slack and Discord notifications. Built-in scikit-learn ML pipeline (`train_model()`, `ml_predict_proba()`). **Jesse MCP** connects AI assistants (Claude, Codex, Cursor) to a local Jesse project. Reinforcement learning is "Coming Soon" — [GitHub jesse-ai/jesse](https://github.com/jesse-ai/jesse)

**OctoBot**
- About 7k stars, 1.3k forks, GPL-3.0. Integrations include Binance, Coinbase, Bybit, Hyperliquid, OKX, KuCoin, MEXC, Bitget and others (15+). A "ChatGPT trading mode" sends market context to OpenAI models and trades on the response; local models via Ollama are also supported. Includes a paper-trading simulator and backtesting — [GitHub Drakkar-Software/OctoBot](https://github.com/Drakkar-Software/OctoBot)

**vectorbt / vectorbt PRO**
- vectorbt (open source): about 10.0k stars, 1.3k forks. License is "Apache 2.0 with Commons Clause" (fair-code), which bans selling products or services that are primarily the software. The README covers backtesting, research and analysis only, with no live execution — [GitHub polakowo/vectorbt](https://github.com/polakowo/vectorbt)
- vectorbt PRO is a separate paid product. It adds parallelisation, more data integrations, portfolio optimisation, limit orders, leverage and "100+ other features". No price is listed on the README — [GitHub polakowo/vectorbt](https://github.com/polakowo/vectorbt)

**backtrader**
- About 23.8k stars, GPL-3.0, 2,404 commits, 64 open PRs. The live integrations named are Interactive Brokers, Visual Chart and Oanda, with no native crypto. The most recent dated item on the page is from 2018 — [GitHub mementum/backtrader](https://github.com/mementum/backtrader)

**QuantConnect LEAN**
- About 22.8k stars, 5.5k forks, Apache-2.0, 13,528 commits. Algorithms are written in Python or C#. The local CLI (`pip install lean`, then `lean backtest/research/optimize/live`) runs in Docker. The repo README does not list crypto brokerages — [GitHub QuantConnect/Lean](https://github.com/QuantConnect/Lean)

**Target repo context**
- TradingAgents itself was not fetched in this pass (out of scope).

### Inferences
Comparison matrix, synthesised from the findings above. "Fidelity" is a qualitative judgement based on architecture.

| Framework | Live crypto | Backtest fidelity | ML/LLM hooks | License | Stars (approx.) | Python fit for LangGraph |
|---|---|---|---|---|---|---|
| CCXT | Yes, 105 exchanges, REST + WS | n/a (connectivity only) | none | MIT | 45k | Excellent: call directly from agent tools |
| Freqtrade | Yes, 7 futures venues incl. Hyperliquid | Candle-based (OHLCV); lookahead/recursive analysis tools | FreqAI, hyperopt | (license not shown on fetched page; see Gaps) | 57k | Good, but a monolithic bot. Integrate via REST API or strategy class |
| Hummingbot | Yes, CEX + DEX, MM-focused | Controller backtests | Condor LLM harness | Apache-2.0 | 21k | Good for execution and MM. Use as an execution sidecar |
| NautilusTrader | Yes, stable on Binance/Bybit/OKX/Coinbase/Kraken/Hyperliquid/dYdX | Highest: event-driven, order-book/tick-level, same code backtest→live | Bring your own | LGPL-3.0 | 32k | Strong, but v1→v2 API churn |
| Jesse | Yes | Candle-based | scikit-learn pipeline, MCP server | MIT | 9k | Good. The MCP is notable for agents |
| OctoBot | Yes | Basic | ChatGPT/Ollama mode | GPL-3.0 | 7k | GPL is viral for distribution |
| vectorbt (OSS) | No | Vectorised (fast, lower fidelity) | none | Apache-2.0 + Commons Clause | 10k | Research and screening only |
| backtrader | No crypto live | Event-driven | none | GPL-3.0 | 24k | Effectively unmaintained |
| LEAN | Yes (via QC brokerages) | Event-driven, high | none built-in | Apache-2.0 | 23k | Heavy: Docker/C#, not idiomatic for LangGraph |

- Recommended layering for an LLM desk:
  - LLM agents (LangGraph) produce **target positions or signals**.
  - A deterministic execution and risk layer turns them into orders: CCXT for simplicity, or NautilusTrader/Hummingbot for fidelity and market making. Hummingbot's Condor design ("LLM decision-making → deterministic execution") points to the same pattern.
  - Research and backtests run in vectorbt or NautilusTrader.
- Licensing for commercial use: MIT and Apache (CCXT, Jesse, Hummingbot, LEAN) are permissive. LGPL (Nautilus) is fine to link as a library. GPL (OctoBot, backtrader, and possibly Freqtrade) constrains redistribution. vectorbt's Commons Clause bars selling it as a product.

### Gaps
- Latest release tags and last-commit dates could not be read (GitHub API blocked; release sections rendered empty). Activity is inferred only from commit counts and current README content.
- Freqtrade's license type was not shown on the fetched page. Prior knowledge says GPL-3.0, but this was not verified this session.
- vectorbt PRO pricing was not found.
- Whether CCXT Pro WebSocket is free/merged in 2026 was not confirmed on the fetched portion. The README shows a Pro column; prior knowledge says it was merged into the free package in 2022, but that was not re-verified.
- LEAN's crypto brokerage list (Binance, Bybit, Coinbase, Kraken, Bitfinex) is not on the repo README and was not verified.

## 2. Exchange APIs: testnets, rate limits, EU (Italy)/US availability, fees

### Takeaway
Since the MiCA transitional period ended on 1 July 2026, EU/Italy access runs through MiCA-licensed entities: Bybit EU (Austria FMA), OKX Europe (Malta MFSA) and Kraken (Central Bank of Ireland). Binance reportedly withdrew its MiCA application and is winding down EU services, including in Italy. In the US, onshore perps became available in 2025–26 via Coinbase (perpetual-style nano BTC/ETH futures) and Kraken (CFTC-regulated perps via Bitnomial, June 2026). Hyperliquid's terms bar US persons. All major venues offer testnet or demo environments. Rate limits are weight-based per IP (Binance) or per IP plus per address (Hyperliquid).

### Cited Findings
**EU / Italy (MiCA)**
- Only MiCA-authorised or passported firms may provide crypto-asset services in Italy after the transition. As of 16 Oct 2026, DefiLlama lists 29 exchanges holding a MiCA licence covering Italy, including Bybit EU, OKX EU and Kraken — [DefiLlama MiCA Italy](https://defillama.com/mica/italy)
- Bybit EU GmbH was authorised as a CASP by Austria's FMA on 28 May 2025. OKX Europe Ltd holds a MiCA CASP licence from Malta's MFSA, granted 27 Jan 2025. Kraken is MiCA-authorised by the Central Bank of Ireland and holds MiFID permissions — [MiCA-licensed exchanges, Tech-Insider July 2026](https://tech-insider.org/mica-licensed-exchanges/); [Cointelegraph: new licences, grace period ends](https://cointelegraph.com/news/new-licenses-issued-eu-mica-grace-period-ends)
- **Binance:** reported to have withdrawn its Greek MiCA application on 21 June 2026, with no CASP licence by the 1 July 2026 deadline, and to be restricting and winding down EU services (France, Italy, Poland and Spain named). It has said it intends to return once licensed. Search summaries describe the situation as "fluid". Primary articles (spaziocrypto, theblock) could not be fetched — [Cointelegraph](https://cointelegraph.com/news/new-licenses-issued-eu-mica-grace-period-ends); [Spaziocrypto CASP list July 2026](https://en.spaziocrypto.com/regulation/mica-authorized-exchanges-casp-list-july-2026/); [The Block](https://theblock.co/post/406766)
- Licence counts conflict between sources. One July 2026 tracker says "only 14 crypto exchanges hold a MiCA trading license as of July 1, 2026" per the ESMA register, while DefiLlama lists 29 for Italy (Oct 2026). The difference is probably definitional or a matter of date — [Tech-Insider](https://tech-insider.org/mica-licensed-exchanges/); [DefiLlama](https://defillama.com/mica/italy)
- Freqtrade now lists separate "Bybit EU", "Gate EU" and "MyOKX" (OKX EEA) exchange IDs, which means EU entities need distinct API endpoints and configs — [GitHub freqtrade/freqtrade](https://github.com/freqtrade/freqtrade)

**US**
- Coinbase launched CFTC-regulated "perpetual-style" futures for US customers (nano BTC and nano ETH via Coinbase Financial Markets). Structurally these are 5-year-expiry futures with an hourly funding rate, settled twice daily. Coinbase also opened a channel (29 May) for US institutional clients to reach global perps and options via its Deribit affiliate — [Decrypt](https://decrypt.co/331180/coinbase-opens-perpetuals-trading-us-customers?amp=1); [The Defiant](https://thedefiant.io/news/cefi/kraken-coinbase-perps-onshore-us-derivatives-launch)
- Kraken launched CFTC-regulated perps for US traders on Kraken Pro, announced 15 June 2026. They clear via NinjaTrader Clearing (dba Kraken Derivatives US, an FCM) and are listed on Bitnomial, which Payward acquired (sources disagree on April vs. May 2026) — [Kraken blog](https://blog.kraken.com/product/kraken-derivatives-us/first-cftc-regulated-perpetual-futures-for-us-traders); [Cointelegraph](https://cointelegraph.com/news/kraken-launches-perpetual-futures-for-us-traders-through-cftc-regulated-venue); [FinanceMagnates](https://www.financemagnates.com/cryptocurrency/kraken-taps-bitnomial-deal-to-unlock-cftc-regulated-crypto-perpetual-futures-in-us/)
- Exchanges were preparing US perpetual launches "ahead of a rule change". The CFTC approved Kalshi's Bitcoin perpetual in late May 2026 — [BNN Bloomberg, Apr 2026](https://www.bnnbloomberg.ca/markets/crypto/2026/04/22/crypto-exchanges-gear-up-to-launch-us-perpetual-futures-ahead-of-rule-change/)
- Binance, Bybit and Hyperliquid have dominated global perp volume without access to US retail — [CryptoSlate](https://cryptoslate.com/america-is-importing-cryptos-perpetual-futures-liquidation-engine/?rand=6792)

**Hyperliquid (on-chain perps)**
- The Terms of Use list the United States and Ontario (Canada), as well as sanctioned jurisdictions, as places where the interface is not permitted. Enforcement is mainly a frontend IP geofence. Bypassing it does not remove the contractual restriction — [Hyperliquid terms (ht.xyz)](https://ht.xyz/terms-of-use); [Datawallet](https://www.datawallet.com/crypto/is-hyperliquid-available-in-the-usa)
- Rate limits: per-IP REST requests share an aggregated **weight budget of 1200/minute**. Separate address-based limits allow **1 request per 1 USDC traded cumulatively** since the address was created. Testnet base URL is `https://api.hyperliquid-testnet.xyz` — [Hyperliquid docs: rate limits](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/rate-limits-and-user-limits); [Chainstack](https://docs.chainstack.com/reference/hyperliquid-getting-started)
- Batched requests count once against IP limits but as *n* against L1 (address) limits — [OnFinality guide](https://onfinality.io/en/learn/hyperliquid-api-rate-limits-guide) (third party)
- Supported in Freqtrade (spot and futures), Hummingbot, NautilusTrader (stable), OctoBot and CCXT — see §1 sources.

**Binance**
- USDⓈ-M futures testnet/demo REST base: `https://demo-fapi.binance.com`, and "most of the endpoints can be used in the testnet platform" — [Binance USDⓈ-M Futures General Info](https://developers.binance.com/docs/derivatives/usds-margined-futures/general-info)
- Every response carries `X-MBX-USED-WEIGHT-(interval)` headers with the IP's used weight. HTTP 429 means a rate or unfilled-order limit was breached, and 418 means an auto-ban for repeated violations. The order rate limit is counted per account — [Binance USDⓈ-M General Info](https://developers.binance.com/docs/derivatives/usds-margined-futures/general-info); [Binance Spot WS API rate limits](https://developers.binance.com/docs/binance-spot-api-docs/websocket-api/rate-limits); [Binance COIN-M General Info](https://developers.binance.com/docs/derivatives/coin-margined-futures/general-info)
- A "6000 weight/min" figure appears in a spot WebSocket API docs example. The current futures limit should be read from `exchangeInfo` rather than hard-coded — [Binance Spot WS API rate limits](https://developers.binance.com/docs/binance-spot-api-docs/websocket-api/rate-limits)
- Spot testnet docs exist (REST and WS) — [Binance spot testnet limits](https://developers.binance.com/legacy-docs/binance-spot-api-docs/testnet/rest-api/limits)

### Inferences
- **For an Italian resident (late 2026):** Bybit EU, OKX (MyOKX/EEA) and Kraken are the MiCA-safe CEX choices; Binance is likely unavailable or winding down. Perpetual futures for EU retail fall under MiFID II (derivatives), not MiCA. Whether Bybit EU or OKX EEA offer perps to Italian retail needs checking per entity; Kraken's MiFID permissions suggest it can. Hyperliquid is not geoblocked for Italy by its terms. Regulatory and tax treatment of on-chain perps for Italian residents is a separate legal question.
- **For a US resident:** use Coinbase (spot via the Advanced Trade API, plus perpetual-style nano futures) or Kraken (spot plus CFTC perps). Offshore Binance, Bybit, OKX global and Hyperliquid are excluded by their terms.
- **Rate-limit design:** an LLM agent loop is slow (seconds per decision), so it will rarely hit REST limits. The risk comes from data polling. Use WebSocket streams (CCXT Pro, Nautilus or Hummingbot adapters) for market data, and keep REST for orders and account state. Read limits dynamically from the `exchangeInfo` / `X-MBX-USED-WEIGHT` headers.
- Background, not re-verified this session: Bybit offers testnet.bybit.com plus "demo trading" on mainnet; OKX offers a demo-trading mode via the `x-simulated-trading: 1` header; Coinbase Advanced has a sandbox for some endpoints; Kraken Futures has a demo environment; dYdX v4 has a public testnet. Treat these as leads to confirm against the official docs.

### Gaps
- **Fees** (maker/taker tiers for Binance, Bybit, OKX, Coinbase Advanced, Kraken, Hyperliquid, dYdX) were not researched this session; no cited figures. Typical VIP-0 perp fees are around 0.02% maker / 0.05% taker on Binance/Bybit/OKX and lower on Hyperliquid, but this is unverified prior knowledge.
- Bybit, OKX, Coinbase, Kraken and dYdX rate limits were not fetched.
- dYdX v4 availability for EU/US was not researched (dYdX was historically geoblocked for US users).
- Binance.US status and capabilities in 2026 turned up no results.
- The exact Binance-EU wind-down timeline for Italy could not be confirmed from primary sources (theblock and spaziocrypto blocked).
- Which EU entities offer perps to Italian retail under MiFID was not confirmed.

## 3. Market data sources: historical OHLCV, tick, order book, funding, on-chain

### Takeaway
Free exchange REST/WS via CCXT is enough for OHLCV and recent funding. For tick-level order-book replay (needed for market making or execution research), **Tardis.dev** is the specialist: from about $450/month on the academic plan, data from 2019. **Kaiko** is the institutional reference: from about $1,000/month, history to 2010. **CoinAPI** claims the broadest exchange coverage with credit-based pricing. **Coinglass/Coinalyze** cover aggregated derivatives metrics (OI, funding, liquidations). Glassnode and CryptoQuant cover on-chain data but were not researched in depth here.

### Cited Findings
- Tardis.dev: spot data from **$450/month (Academic) or $900 (Solo)**, history from 2019 (per a third-party comparison table). Recommended "if you need tick-level history — full order book depth snapshots plus incremental updates" — [Coinranking: best historical crypto data APIs](https://coinranking.com/blog/best-historical-crypto-data-apis/); [CoinAPI vs Tardis](https://www.coinapi.io/blog/best-alternative-to-tardis-dev-coinapi-comparison)
- Tardis has "6+ years of tick-level history" (per competitor CryptoHFTData, which positions itself as offering free L2 order books) — [CryptoHFTData vs competitors](https://www.cryptohftdata.com/cryptohftdata-vs-competitors)
- Kaiko: exchange-level data from 2010, **from $1,000/month** (third-party table). Tick-level trades and L2 order-book snapshots since 2010 — [Coinranking](https://coinranking.com/blog/best-historical-crypto-data-apis/); [CoinGecko institutional data API guide](https://www.coingecko.com/learn/best-institutional-crypto-data-api)
- CoinAPI: unified API with credit-based pricing. Claims tick-by-tick L1/L2/L3 data from 400+ exchanges (vendor's own claim) — [CoinAPI blog](https://www.coinapi.io/blog/best-institutional-crypto-market-data-api); [CoinAPI vs Kaiko](https://www.coinapi.io/blog/coinapi-vs-kaiko-crypto-market-data-comparison)
- A developer comparison weighs Coinglass API vs Tardis vs Coinalyze for derivatives data (funding, OI, liquidations) — [DEV: Coinglass vs Tardis vs Coinalyze](https://dev.to/great-time-flies/coinglass-api-vs-tardis-vs-coinalyze-how-to-choose-a-crypto-derivatives-data-api-1ahf)
- 2026 alternatives roundup covering Kaiko, CoinAPI and CoinDesk (formerly CCData/CryptoCompare) data APIs — [HackerNoon 2026](https://hackernoon.com/the-best-alternatives-to-kaiko-coinapi-and-coindesk-data-apis-in-2026-pricing-coverage-and-latency)
- NautilusTrader lists data-provider integrations alongside its venues. It supports order-book and tick backtests, which fit Tardis-format data — [GitHub nautechsystems/nautilus_trader](https://github.com/nautechsystems/nautilus_trader)

### Inferences
Tiered data plan for the desk:

| Tier | Sources |
|---|---|
| **Free** | CCXT `fetch_ohlcv`, `fetch_funding_rate_history`, `fetch_open_interest` against each exchange; Binance's public bulk data dumps (data.binance.vision, unverified this session); Hyperliquid info endpoints |
| **Low-cost** | Coinglass or Coinalyze API for cross-exchange funding, OI, liquidations and long/short ratios (useful LLM "sentiment" features) |
| **Paid research** | Tardis.dev for L2/L3 replay into NautilusTrader/Hummingbot backtests |
| **Institutional** | Kaiko or CoinAPI for reference rates and broad coverage |
| **On-chain** | Glassnode or CryptoQuant, for slower swing signals such as exchange flows and MVRV |

- CryptoCompare has been rebranded under CoinDesk Data (formerly CCData), per the HackerNoon title. Code referencing the old "CryptoCompare" API may be outdated.
- Most comparison sources here are vendor or competitor blogs, so price points are indicative only.

### Gaps
- Official current pricing pages for Tardis, Kaiko, CoinAPI, Amberdata, Coinglass, Glassnode and CryptoQuant were not fetched. Amberdata, Glassnode and CryptoQuant were not researched in detail (no cited facts).
- The free tiers of CoinDesk Data (ex-CCData) and Coinglass were not verified.

## 4. Systematic strategies that work in crypto, and realistic expectations

### Takeaway
Funding/basis carry has historically been the most robust crypto "alpha". Recent research shows it has compressed sharply: Sharpe fell from about 6.5 over 2020–25 to about 4 since 2024, and it was reported negative in 2025. Basis can be very large (over 40% a year at times) but limits to arbitrage are real. Cross-exchange arb spreads are rare and mostly vanish after costs. Trend-following/time-series momentum remains the standard directional baseline. Market making is an infrastructure and latency game that an LLM loop cannot win on speed; it fits only as a deterministic executor that the agent parameterises.

### Cited Findings
- **Carry compression:** an arXiv paper ("Cryptocurrency as an Investable Asset Class: Coming of Age", 2510.14435) reports the crypto carry trade's annualised Sharpe fell from 6.45 (2020–2025) to 4.06 (2024 onward) and turned negative in 2025. Most of the return comes from funding. The paper argues that funding premia harvested by delta-neutral products such as Ethena are neither guaranteed nor permanent. (Read from a search summary; full text blocked.) — [arXiv 2510.14435](https://arxiv.org/pdf/2510.14435)
- **Basis size:** a BIS working paper (Schmeling, Schrimpf, Todorov; revised Oct 2025) finds the crypto futures-spot basis sometimes exceeds 40% per year. Interest-rate differentials cannot explain it, and arbitrage capital stays limited — [BIS WP 1087](https://www.bis.org/publ/work1087.pdf)
- **Perp no-arbitrage deviations:** He and Manela (arXiv 2212.06888) find perpetual futures deviations from no-arbitrage prices are far larger than in FX. Funding arbitrage is not risk-free, because perps have no maturity at which to lock in convergence — [arXiv 2212.06888](https://arxiv.org/html/2212.06888v5)
- **Cross-exchange arb:** only 17% of observations show spreads of at least 20 bps, and only 40% of the best opportunities stay profitable after transaction costs and spread reversals — [MDPI Mathematics 14(2):346](https://www.mdpi.com/2227-7390/14/2/346)
- **Cross-sectional funding carry:** a non-peer-reviewed practitioner write-up argues the simple funding-level trade no longer beats cash, but a cross-sectional funding-carry factor still has a modest positive net Sharpe out of sample. Unverified — [Alpha Research Paper 2](https://bryanvine.github.io/alpha-research/paper2.html)
- **Carry framework (cross-asset):** Koijen, Moskowitz, Pedersen and Vrugt's "Carry" paper — [CMU CarryTrade PDF](https://www.andrew.cmu.edu/user/azj/files/CarryTrade.v1.0.pdf)
- **Market-making tooling exists off the shelf:** Hummingbot pure, Avellaneda and XEMM strategies; arbitrage and XEMM executors — [GitHub hummingbot/hummingbot](https://github.com/hummingbot/hummingbot)

### Inferences
Realistic strategy menu for an LLM-driven desk, ordered by fit:

1. **Trend-following / time-series momentum on liquid perps** (BTC, ETH, top 10–20) with volatility targeting. Low turnover suits LLM latency. The LLM's role is regime and risk overlay (e.g. de-risk around macro events or exchange incidents), not signal generation from scratch.
2. **Funding/basis carry:**
   - Long spot plus short perp, or cross-exchange funding spread.
   - Expect single-digit to low-teens % APR in normal regimes, not the 2021–24 levels, given the documented compression.
   - Main risks: funding flips negative, a short-leg liquidation during spikes, exchange or counterparty failure (FTX-type), stablecoin depeg, and capital split across venues.
3. **Cross-sectional funding/momentum factors** across many perps: plausible, but costs dominate at retail fee tiers.
4. **Mean reversion** (intraday, pairs/stat-arb): works sporadically. Very sensitive to fees and slippage and prone to regime breaks, so backtest with tick/L2 data (Tardis + Nautilus).
5. **Cross-exchange arbitrage and market making:** not a fit for LLM decision loops. Latency-bound, and per the MDPI result most arb opportunities disappear after costs. If pursued, run Hummingbot/Nautilus deterministically, with the LLM only adjusting spreads or inventory limits.

General pitfalls:
- Look-ahead and survivorship bias (delisted perps).
- Funding modelled as a continuous rather than discrete payment.
- Ignoring fees and borrow costs.
- Candle-based backtests overstating limit-order fills (a Freqtrade/Jesse/vectorbt limitation compared with Nautilus order-book simulation).
- LLM-specific: non-determinism, prompt sensitivity, and overtrading (see §5).

### Gaps
- No primary 2025–26 study on crypto time-series momentum returns was retrieved this session. The trend-following claim is based on general practitioner consensus, not a cited figure.
- No hard numbers on market-making profitability for small desks.
- The arXiv 2510.14435 figures are taken from a search summary. The full text could not be opened to confirm the exact periods and definitions.

## 5. LLM / AI-agent crypto trading projects with live results

### Takeaway
nof1's **Alpha Arena** is the main public live benchmark. Season 1 ran crypto perps on Hyperliquid with $10k per model; Qwen 3 Max won with about +22% over 17 days, ending 3 Nov 2025. Four of six frontier models lost money, and GPT-5 reportedly lost about 60%+. In Season 1.5 (US stocks), "Mystery Model" (reportedly Grok 4.20) won with about +12%, but only 6 of 32 results were positive. The evidence suggests current LLMs are not reliably profitable autonomous traders. Behavioural differences such as trade frequency dominate outcomes, which argues for LLM-as-overlay with hard deterministic risk limits.

### Cited Findings
- **Alpha Arena Season 1:** ran on Hyperliquid crypto perps with a $10,000 starting balance per model. Qwen 3 Max won with about **+22%** after 17 days (ended 3 Nov 2025) — [GNcrypto](https://www.gncrypto.news/news/qwen-wins-alpha-arena-season-1-with-22-percent-returns/)
- Four of six AI models suffered losses — [ForkLog](https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/); [KuCoin News](https://www.kucoin.com/news/flash/ai-trading-models-struggle-in-live-market-tests-majority-of-systems-report-losses)
- ChatGPT/GPT-5 led the losses at about −63% per Protos. Sources report the GPT-5 figure differently — [Protos](https://protos.com/?p=108637)
- Mid-competition, DeepSeek and Grok were profitable while Gemini "imploded" — [Decrypt](https://decrypt.co/345006/ai-crypto-trading-showdown-deepseek-grok-winning-gemini-implodes?.tsrc=rss); [Yahoo Finance](https://finance.yahoo.com/news/ai-crypto-trading-showdown-deepseek-202512124.html)
- **Season 1.5 (US tech stocks):** "Mystery Model" (Grok 4.20) won with about +12% on average. Of 32 trading results only 6 were gains, and the overall portfolio fell about 33%. Under the same prompt, Qwen executed 1,418 trades in one round while Grok 4.20 placed 158 orders — [ForkLog: Grok 4.2 triumphs](https://forklog.com/en/ai-model-grok-4-2-triumphs-in-trading-tournament/)
- nof1 said Season 2 would add web search, longer reasoning, more data sources and multi-step execution. Published Season 2 results could not be confirmed as of Nov 2026 — search summary of [ForkLog](https://forklog.com/en/?p=90617)
- Commentary on why AI bots "aren't ready to replace your fund manager" (May 2026) — [ThinkAdvisor](https://www.thinkadvisor.com/amp/2026/05/06/why-ai-bots-arent-ready-to-replace-your-fund-manager/)
- **Framework-level LLM integrations:**
  - Hummingbot **Condor**: LLM decisions sent to deterministic execution through the Hummingbot API — [GitHub hummingbot](https://github.com/hummingbot/hummingbot)
  - OctoBot ChatGPT/Ollama trading mode — [GitHub OctoBot](https://github.com/Drakkar-Software/OctoBot)
  - Jesse MCP for Claude, Codex and Cursor — [GitHub jesse](https://github.com/jesse-ai/jesse)

### Inferences
- Alpha Arena's design (identical prompt and capital on Hyperliquid, public wallets) is a useful template for evaluating a TradingAgents crypto extension. Paper or testnet first, then small capital on Hyperliquid or an EU CEX, with every decision logged.
- The 1,418 vs. 158 trades contrast suggests **turnover control** (minimum holding period, fee-aware decisions, max trades per day) is the single most important guardrail for LLM traders.
- With 17-day seasons and a handful of models, results are statistically weak, so wins are not proof of skill. Treat them as evidence of failure modes (overtrading, leverage misuse, poor stop discipline) rather than of an edge.

### Gaps
- Official nof1 leaderboard numbers for all models were not fetched (forklog and nof1 sites unverified this session). Per-model Season 1 returns other than Qwen and GPT-5 are not cited.
- No peer-reviewed benchmark of LLM agents on live crypto CEX trading was found in this pass.
- Other AI-agent projects on Hyperliquid (e.g. agent vaults, ElizaOS/Virtuals-style trading agents) were not researched. A `nof1-ai` GitHub repo could not be verified.
