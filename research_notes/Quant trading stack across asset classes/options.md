# Quant trading stack for systematic options trading (US equity/index options + crypto options) for an autonomous LLM-driven Python desk

Research date: 2026-11-30. Method note: web search worked, but direct page fetches to broker doc sites (docs.alpaca.markets, interactivebrokers.com) were blocked by this session's network allowlist. So many findings rest on search-result summaries of secondary sources (comparison blogs, vendor pages) rather than primary docs. Where a claim comes from background knowledge and was not re-verified this session, it sits under "Inferences" and is labelled as such. Verify all prices and limits against vendor docs before building.

## 1. Brokers with options APIs and paper trading, and EU (Italy) vs US availability

### Takeaway
For US residents the practical API-first options brokers are Alpaca (Level 1-3, multi-leg, free paper with Level 3), Tradier (sandbox, cheap per-contract), tastytrade (Open API + sandbox, OAuth refresh token reportedly non-expiring), IBKR (broadest coverage, TWS/Gateway API, paper account), Schwab (Trader API, but 7-day refresh-token expiry hampers unattended bots and no API paper environment), and Webull (OpenAPI with a sandbox/paper environment added around mid-2026). For an Italian resident, IBKR (via its EU entity) is effectively the only mainstream route to US-listed options. US-domiciled ETFs are blocked for EU retail under PRIIPs (no KID), and the treatment of US options is murkier and handled at account level. Crypto options are concentrated on Deribit (now owned by Coinbase), with OKX/Bybit/Binance as secondary venues. EU access depends on the exchange's MiCA/MiFID entity.

### Cited Findings
**Alpaca**
- Alpaca supports single- and multi-leg options for both paper and live trading. Multi-leg strategies can be submitted in a single request — [Alpaca options page](https://alpaca.markets/options?deviceId=7f6f81cd-71f7-45eb-8d87-720d9ab0df56); [Alpaca homepage](https://alpaca.markets/)
- Multi-leg (Level 3) options were made available in the Trading API and dashboard in paper in January 2025. All paper accounts automatically get Level 3 — [Alpaca on X](https://x.com/AlpacaHQ/status/1881703433209627125); [Alpaca blog: Level 3 options](https://alpaca.markets/blog/level-3-options-trading-now-available-with-alpacas-trading-api/)
- A secondary source says Alpaca supports options Levels 1-3, with multi-leg orders of up to 4 legs (not confirmed in primary docs this session). A 2026 review reports a fresh paper account started at options level 3 and zero commissions on multi-leg orders — [MyLinedChart comparison](https://mylinedchart.com/resources/articles/ibkr-vs-alpaca-vs-tradier-for-technical-traders-api-stack-fit-checklist); [digitalbydefault Alpaca review 2026](https://digitalbydefault.ai/blog/alpaca-markets-review-2026)
- Alpaca's options coverage is newer than competitors', so edge cases have less community documentation — [Kagels Alpaca review](https://kagels-trading.com/blog/alpaca-review/)

**Schwab, tastytrade, Tradier, Webull** (all from secondary sources, not primary docs)
- **Schwab:**
  - The Trader API is for individual developers with a Schwab account. Access requires an application through the developer portal, reportedly reviewed in about 2 business days.
  - Paper trading is thinkorswim paperMoney, which is separate from the API.
  - Options cost about $0.65/contract.
  - The refresh token expires every 7 days, which forces periodic re-login for unattended bots.
  — [JorgAI best brokers 2026](https://jorgai.com/blog/best-brokers-automated-trading-2026); [fincodelabs stock trading API quirks](https://fincodelabs.com/en/blog/stock-trading-api)
- **tastytrade:** Open API with OAuth and a sandbox. Options cost $1/contract to open and $0 to close, capped at $10/leg. The OAuth refresh token is reportedly non-expiring. A pending session-token change was flagged — [coveredcallcalculator broker checklist 2026](https://coveredcallcalculator.net/guides/broker-feature-comparison-options-trader-2026); [lantern-os issue #3641](https://github.com/alex-place/lantern-os/issues/3641)
- **Tradier:** Sandbox environment, with API access included in plans. Options cost up to $0.35/contract. Supports multi-leg and OTO/OCO orders. Sandbox rate limits are lower than production — [quantwheel options brokers with API](https://quantwheel.com/marketplace/brokers/with/api); [BrokerChooser algo brokers US](https://brokerchooser.com/best-brokers/best-brokers-for-algo-trading-in-the-united-states)
- **Webull:**
  - The OpenAPI covers options. Access requires an application, reviewed in about 1-2 business days.
  - A sandbox/paper environment was reportedly added around July 2026.
  - Equity options are $0 per contract, and some index options are about $0.50/contract.
  — [JorgAI Webull API 2026](https://jorgai.com/blog/webull-api-2026-keys-order-rules-rate-limits)

**EU / Italy: PRIIPs/KID**
- IBKR's FAQ says it blocks EEA retail trading in a PRIIP when no KID exists, and it lists ETFs and options among PRIIP products. Some large US ETFs can be traded as CFDs instead — [IBKR PRIIPs FAQ (via search summary; direct fetch blocked)](https://www.interactivebrokers.com/support/faq/content/priips-regulation-1136192471)
- US-domiciled ETFs generally cannot be newly bought by EU retail investors because US issuers don't publish KIDs. Existing holdings can usually be held or sold. Workarounds:
  - UCITS equivalents
  - MiFID II elective-professional classification at IBKR
  - non-EU brokers, at the cost of losing EU investor protection and possible US estate-tax exposure
  — [BrokerChooser Italy](https://brokerchooser.com/best-brokers/best-international-online-brokers-for-citizens-in-italy); [FinancialExpertClass](https://financialexpertclass.com/how-to-legally-buy-usa-etfs-from-europe/); [QuantRoutine](https://quantroutine.com/learn/how-to-invest-in-us-etfs-from-europe/); [Logical-Invest](https://logical-invest.com/u-s-etfs-unavailable-to-european-investors-pripps-and-kid/)
- US options for EU retail: one source says the PRIIPs/KID regime (not US export rules) is the main reason most EU brokers don't offer US options to retail, and that IBKR handles it with account-level flagging. The same page contradicts itself: it says IBKR offers no US options to retail, and also calls IBKR the only major EU broker with a full US options chain — [Freenance EU options brokers 2026](https://freenance.io/comparisons/best-broker-for-options-trading-eu-2026/)
- The "buy a call / sell a put on a US ETF, then exercise or get assigned to obtain the ETF" workaround is circulated online. One source says it is possible, another says it could not confirm it — [FinancialExpertClass IBKR](https://financialexpertclass.com/why-interactive-brokers-stands-out-for-etf-investors-in-europe/); [FinancialExpertClass how-to](https://financialexpertclass.com/how-to-legally-buy-usa-etfs-from-europe/)

**Crypto options venues**
- **Deribit ownership:**
  - Coinbase agreed in May 2025 to buy Deribit, the largest BTC/ETH options venue, for about $2.9B ($700M cash + 11M COIN shares) — [The Block](https://www.theblock.co/news/business/2025-05-08-coinbase-agrees-to-acquire-crypto-derivatives-exchange-deribit-in-record-2-9-billion-deal-353657); [CoinDesk](https://www.coindesk.com/business/2025/05/08/coinbase-buys-deribit-for-usd2-9b)
  - A less authoritative source says the deal closed on 14 Aug 2025 — [Coinlaw](https://coinlaw.io/coinbase-deribit-acquisition-crypto-options/)
  - Analysis notes that offering Deribit's options to US customers would need additional CFTC approvals — [Banking Dive](https://www.bankingdive.com/news/coinbase-acquire-deribit-2-point-9-billion-deal-derivatives-options-trump-kraken-ripple-nexo/747625/)
- **API docs and ccxt:** A community mirror of crypto-options exchange API docs covers Deribit (options-first, full API), Bybit V5, OKX and Binance. ccxt supports Deribit API v2 — [dzmbs/options-docs](https://github.com/dzmbs/options-docs); [ccxt](https://github.com/ccxt/ccxt)
- **EU/Italy access** (single commercial blog, unverified):
  - OKX holds MiCA authorization via Malta.
  - Derivatives require a MiFID II licence, which lets Kraken and OKX offer regulated futures in the EU while Bybit EU cannot.
  - Binance reportedly exited the bloc. This conflicts with Binance's own offerings.
  — [Datawallet Italy exchanges 2026](https://www.datawallet.com/crypto/best-crypto-exchanges-italy)
- NautilusTrader has an OKX adapter that exposes options Greeks — [NautilusTrader OKX integration](https://nautilustrader.io/docs/latest/integrations/okx/)

### Inferences
- An unattended agent should avoid brokers that force interactive re-auth. Schwab's 7-day refresh token needs a human-in-the-loop or browser automation every week. tastytrade, Tradier and Alpaca are friendlier for headless operation.
- Background knowledge, not re-verified this session:
  - IBKR offers a full paper-trading account mirroring the live account, accessed through TWS/IB Gateway (and libraries such as ib_async/ib_insync). The Gateway requires a daily restart and periodic 2FA re-login. That is a notable operational burden for autonomous desks.
  - Deribit runs a public testnet at test.deribit.com with the same API as production. That makes it the best free crypto-options sandbox.
  - OKX and Bybit offer demo/testnet environments as well.
  - E*TRADE (Morgan Stanley) has a legacy REST API with options and a sandbox, but it is rarely used for new algo builds.
- For an Italian resident: (a) IBKR Ireland is the default for US index options (SPX/XSP), with options-level approval and possibly the elective-professional route. (b) Eurex options (e.g., OESX on Euro Stoxx 50) avoid the PRIIPs/KID problem because EU exchanges/brokers publish KIDs. (c) Crypto options access depends on the exchange's EU entity. Deribit is Dubai/Panama-based, so EU residents use it under reverse solicitation, a legal grey zone after MiCA.
- Italian tax treatment (redditi diversi, 26%, and the "regime amministrato" vs "dichiarativo" choice with foreign brokers) materially affects net VRP returns. It was not researched here.

### Gaps
- No primary-source confirmation of Alpaca's exact leg limit, expiration-day auto-close rules or index-option (SPX) support. docs.alpaca.markets was blocked.
- No authoritative (ESMA/CONSOB/IBKR) statement on whether EU retail clients can trade US-listed equity/index options at IBKR without professional status. Secondary sources contradict each other.
- No verified detail on Binance Options, Bybit options (USDC-settled) or OKX options availability for Italian residents in late 2026.
- tastytrade's official MCP server release date (reported as Sept 2026) comes from a single secondary source.

## 2. Data: historical options chains/greeks/IV and real-time chains

### Takeaway
Tiered choices: Massive (formerly Polygon.io) for cheap raw entry, ThetaData for deep, cheap historical tick/greeks, Databento for raw OPRA tick by usage (no greeks), ORATS for computed greeks, IV surfaces and backtesting, and Tardis.dev for historical Deribit/OKX/Bybit options. Institutional-grade vendors are CBOE DataShop/LiveVol and OptionMetrics IvyDB (academic standard). Prices vary across sources.

### Cited Findings
- **Massive (formerly Polygon.io):**
  - Options tiers run free to $199/month. The free tier is end-of-day only with about 5 calls/minute, with about 2 years of history on the free tier and 5+ years at the top tier — [agenttrading.ai historical options data](https://agenttrading.ai/historical-options-data)
  - An ORATS-authored (competitor) comparison says Massive provides only a live snapshot for greeks/IV, missing for some contracts, and that its S3 daily flat files have no greeks — [ORATS vs Massive](https://orats.com/compare/orats-vs-massive)
- **ThetaData:** About $40/$80/$160/month with roughly 4/8/12 years of history. Includes greeks, IV and tick history. Retail tiers are personal-use only — [FlashAlpha options data APIs 2026](https://flashalpha.com/articles/best-options-data-apis-2026); [FlashAlpha pricing comparison](https://flashalpha.com/articles/options-data-pricing-comparison-flashalpha-thetadata-polygon-spotgamma-squeezemetrics)
- **Databento:** Raw OPRA tick data. Historical is pay-per-GB and the Standard subscription is about $199/month, with some free credits for new accounts. No greeks/IV, so you compute them yourself — [QuantVPS options data API](https://www.quantvps.com/blog/options-data-api); [waylandz provider comparison](https://waylandz.com/quant-book-en/Data-Provider-Comparison/)
- **ORATS:**
  - API plans start around $199/month (another source says $99, so pricing conflicts).
  - 1-minute history from August 2020. End-of-day history from 2007 with greeks and IV, plus vol forecasts and a backtester. Bulk files are priced separately.
  — [QuantVPS historical options data](https://www.quantvps.com/blog/download-historical-options-data); [Medium options data APIs 2026](https://medium.com/@diseasex/best-options-data-apis-2026-7-compared-pricing-free-tiers-d3833b7cf2f0)
- **Tardis.dev:** Tick-level historical market data for crypto venues, including Deribit options — [Tardis.dev](https://tardis.dev/)
- **Real-time:** Chain MCP servers can source live chains from Tradier or Alpaca, with greeks/IV where the provider supplies them — [blake365/options-chain](https://github.com/blake365/options-chain)

### Inferences
- Background knowledge, not re-verified:
  - OptionMetrics IvyDB US (from 1996, via WRDS) is the academic standard for VRP research but is priced institutionally.
  - CBOE DataShop/LiveVol sells EOD and intraday option quote/calc files, including SPX/SPXW.
  - Deribit's own public API serves real-time chain, greeks and mark IV for free.
- A cost-efficient stack for a small desk:
  - ThetaData (or ORATS EOD) for research and backtests
  - broker feed for live chains
  - Tardis for crypto history
  - Deribit/OKX public APIs for live crypto chains
- Use Databento only if you need tick-level fill realism.
- If the data lacks greeks (Databento, Massive flat files), the desk must run its own IV/greeks pipeline: rates/dividend curve, American-exercise handling for single-stock options.

### Gaps
- Current (Nov 2026) pricing for CBOE DataShop/LiveVol, OptionMetrics IvyDB and Tardis options datasets was not retrieved.
- No independent data-quality comparison (missing strikes, stale quotes, greeks methodology) was found. The vendor comparisons are self-interested.

## 3. Libraries: pricing, greeks, vol surfaces and options backtesters

### Takeaway
Use py_vollib or py_vollib_vectorized for fast European/Black-76 IV and greeks on whole chains, and QuantLib-Python for American options, term structures and exotic needs. Fit surfaces with SVI/SSVI, which usually means custom code. For backtesting, NautilusTrader now has first-class options support with venue greeks and a local BS greeks calculator. QuantConnect LEAN supports equity and index options, and Optopsy is a lightweight pandas-based backtester. None of these simulates options fills realistically out of the box.

### Cited Findings
- **py_vollib_vectorized:**
  - Vectorized wrapper over py_vollib that accepts numpy arrays and pandas Series/DataFrames for prices, IV and greeks. Importing it patches py_vollib functions.
  - MIT licence, about 150 GitHub stars, on PyPI.
  - An open issue reports outputs matching undiscounted Black prices (missing discount factor), so validate before use.
  — [GitHub marcdemers/py_vollib_vectorized](https://github.com/marcdemers/py_vollib_vectorized); [docs](https://py-vollib-vectorized.readthedocs.io/en/latest/installation.html)
- **py_vollib:** A fast, numerically robust library for Black-Scholes pricing, greeks and IV for European options — [awesome-open-source-trading](https://github.com/jinliyl/awesome-open-source-trading)
- **NautilusTrader:**
  - Supports options with venue-provided greeks streaming and a local Black-Scholes greeks calculator for risk management.
  - Options-chain backtests need a prebuilt catalog with per-contract quotes and greeks, and the passive fill model does not simulate queue position.
  — [NautilusTrader options concepts](https://nautilustrader.io/docs/nightly/concepts/options/); [raawaa93/Sol issue #160](https://github.com/raawaa93/Sol/issues/160)
- **Optopsy:** Listed as a Python options backtester in curated lists. No feature detail was retrieved — [awesome-open-source-trading](https://github.com/jinliyl/awesome-open-source-trading)
- **0DTE:** There is a GitHub topic with open-source 0DTE tools — [GitHub topic 0dte](https://github.com/topics/0dte)

### Inferences
Background knowledge, not re-verified this session:
- **QuantLib / QuantLib-Python:**
  - Industrial-strength pricing: BSM, Heston, binomial/FD for American options, and yield/dividend curves.
  - Slow per-option relative to vectorized BS, so it is best for American single-stock options and calibration rather than whole-chain IV.
- **mibian:** Simple, unmaintained BS/GK pricer, fine for teaching only.
- **opstrat:** Payoff-diagram plotting library, not a pricer.
- **vollib:** The underlying "Let's Be Rational" (Jäckel) IV algorithm that py_vollib wraps.
- **SVI/SSVI:** Gatheral's raw SVI and Gatheral-Jacquier SSVI (arbitrage-free surface conditions) are the standard parametric fits. Implementations are mostly small GitHub repos or notebooks. Many desks write their own SVI fit with scipy.optimize, plus butterfly and calendar arbitrage checks.
- **QuantConnect LEAN:**
  - Supports equity options, index options (SPX, including SPXW weeklies/dailies, VIX), and futures options.
  - Provides chain universes, greeks/IV via its pricing models, and assignment simulation.
  - Usable locally via LEAN CLI, but historical options data mostly comes from QuantConnect's cloud data.
- **Crypto options:** Deribit options are European, cash-settled and coin-margined (inverse). Pricing uses Black-76 on the futures price, and PnL is in BTC/ETH, so a USD-hedged book needs an extra hedge of the coin collateral.

### Gaps
- No official QuantConnect LEAN docs retrieved on SPXW/0DTE support and data costs. The search only surfaced a community example repo.
- Optopsy's current maintenance status and features were not verified.
- No vetted, maintained SVI/SSVI Python package was identified.

## 4. Strategies with evidence, tail risk/blowups, and risk controls for an automated desk

### Takeaway
The volatility risk premium is real and persistent: implied vol historically runs about 4 vol points above realized on the S&P 500. Systematic put-writing (CBOE PUT) delivered equity-like returns with about two-thirds of equity volatility and a max drawdown of about 33% vs about 51% for the S&P. But short-vol returns are negatively skewed and episodically catastrophic (XIV/LJM Feb 2018, OptionSellers.com Nov 2018). 0DTE is now about 65% of SPX volume, and early evidence on short-dated put-writing is promising but short-sample. An autonomous desk should trade only defined-risk structures, size by worst-case loss, and enforce portfolio-level greek limits.

### Cited Findings
**VRP / put-write evidence**
- Bondarenko's CBOE study: implied vol averaged about 19.3% vs realized about 15.1% since 1990. PUT max drawdown about -32.7% vs -50.9% for the S&P 500, with a longest drawdown of 29 months — [Bondarenko 2019, Cboe](https://cdn.cboe.com/resources/education/research_publications/PutWriteCBOE19_v14_by_Prof_Oleg_Bondarenko_as_of_June_14.pdf)
- Ennis Knupp evaluation of PUT: annualized standard deviation 9.91% vs 15.39% for the S&P 500. ATM put premium averaged about 19.8%/yr (older sample) — [Ennis Knupp / Cboe](https://cdn.cboe.com/resources/education/research_publications/PUTIndexEnnisKnupp.pdf)
- Cboe note: PUT max drawdown -32.66% since July 1986, with a 30-month longest drawdown. The VIX minus 30-day realized gap averaged about 3.33 vol points since 2013 — [Cboe insights: cash-secured put writing](https://www.cboe.com/insights/posts/generating-income-and-managing-risk-cash-secured-put-writing-in-a-low-equity-return-environment)
- Neuberger Berman practitioner paper on put-writing as a VRP harvest — [NB "Simply Put"](https://www.nb.com/-/media/NB/Article-Assets/u0346_1119_simply_putwriting.ashx)
- 2025/2026 paper on sizing put-writing:
  - Daily-rolling 0-5 DTE far-OTM SPX puts showed superior risk-adjusted returns.
  - A Kelly-VIX hybrid sizing rule controlled drawdowns, especially in 2024.
  - Reported drawdowns: PUT 29%, WPUT 26%, S&P 500 34% in its sample.
  - Short sample, backtest only.
  — [arXiv 2508.16598](https://arxiv.org/pdf/2508.16598); [ScienceDirect version](https://www.sciencedirect.com/science/article/pii/S0950705126010579)
- Learning-to-rank approach to harvesting the VRP (2026 preprint) — [arXiv 2608.24786](https://arxiv.org/pdf/2608.24786)

**0DTE**
- 0DTE reached a record 66.2% of SPX options volume in July 2026 (Cboe). It was 65% in May 2026 per Cboe Q2 2026 slides. June 2026 SPX 0DTE ADV hit a record of about 3.3M contracts — [Cboe July 2026 volume release](https://ir.cboe.com/news/news-details/2026/Cboe-Global-Markets-Reports-Trading-Volume-for-July-2026/default.aspx); [TradeInformer](https://tradeinformer.com/institutional-trading/cboe-reports-july-options-and-fx-growth-as-0dte-reaches-66-2-of-spx-volume); [Investing.com Cboe Q2 2026](https://www.investing.com/news/company-news/cboe-q2-2026-slides-record-revenue-0dte-options-surge-to-65-of-spx-93CH-4828641)
- SPX 0DTE ADV grew from 388k contracts (Q1 2022) to 1.98M (Q1 2025). Retail was an estimated 53% of SPX 0DTE volume in August 2025 (Cboe) — [Concretum Research](https://concretumgroup.substack.com/p/the-rise-of-0dte-options); [joincfu stats](https://joincfu.com/blog/options-trading-statistics)

**Documented blowups**
- **Volmageddon (5 Feb 2018):**
  - The VIX more than doubled in one session. XIV (Credit Suisse inverse VIX ETN) lost about 93-97% (sources differ on session vs after-hours), triggering the prospectus "acceleration event" (≥80% daily loss).
  - Credit Suisse announced termination on 6 Feb, with 15 Feb as the last trading day.
  — [ConvexTrade](https://convextrade.com/history/2018-volmageddon); [IWP Finance](https://iwpfinance.com/case-studies/volmageddon-2018); [Freeport Markets](https://freeportmarkets.com/logbook/volmageddon.html)
- **LJM Preservation and Growth Fund (short S&P options):**
  - Assets fell from $812M to $14M in Feb 2018 (about 82% loss), with liquidation by 29 March 2018.
  - The manager cited inability to reduce risk as illiquidity spiked in the afternoon — [Reuters via Yahoo Finance](https://finance.yahoo.com/news/u-ljm-fund-lost-most-152828038.html)
- **OptionSellers.com (James Cordier), Nov 2018:**
  - Large naked short natural-gas calls and crude puts, with hedging largely abandoned.
  - INTL FCStone liquidated about 300 client accounts and sought about $35.3M in debit balances from clients. Individual clients could owe up to $1.4M, so clients lost more than 100% of equity.
  - Total losses were about $150M+.
  — [Bloomberg](https://www.bloomberg.com/news/articles/2018-11-29/broker-seeks-millions-from-customers-of-wiped-out-fund-manager); [BusinessWire](https://www.businesswire.com/news/home/20181205005817/en/); [Institutional Investor](https://www.institutionalinvestor.com/index%2Ephp/article/2bsx4k0wcflzwsbz26i9s/culture/remember-wall-streets-viral-laughingstock-optionseller-com); [Early Retirement Now analysis](https://earlyretirementnow.com/2018/12/18/the-optionsellers-debacle/)

### Inferences
**Strategy notes (background knowledge, not re-verified)**
- Covered calls (CBOE BXM) historically show lower volatility but lag in strong bull markets.
- Iron condors and short strangles harvest the same VRP as put-writing but add call-side short-squeeze risk.
- Dispersion (short index vol, long single-stock vol) harvests the implied-correlation premium. It needs many single-name legs and is capital and execution-intensive, so it is impractical for a small LLM desk.
- Delta-hedged short options isolate the VRP but incur transaction costs and gamma losses in gaps.
- **Crypto VRP:** BTC/ETH implied vol has historically also exceeded realized on average, but jumps (and inverse coin-margined PnL) make crypto short-vol tail risk more severe. Not verified with a source this session.

**Lessons from the blowups for an autonomous desk**
- Never sell naked/undefined-risk options (OptionSellers and LJM both did).
- Liquidity disappears precisely when you need to cut risk (LJM).
- Losses can exceed account equity on naked shorts (FCStone debit balances).
- Leveraged short-vol products can go to zero in one day (XIV).

**Concrete risk-control rules for an LLM-driven desk** (synthesis, not sourced)
1. **Defined-risk structures only:** credit spreads, iron condors, put spreads, long-wing butterflies. Size each trade by max loss: e.g., ≤1-2% of NAV per position and ≤ about 10-15% NAV aggregate max loss across all open structures.
2. **Portfolio greek caps, enforced by deterministic code outside the LLM:**
   - Net short vega ≤ X% NAV per 1 vol point
   - Short gamma limit expressed as P&L for a ±3%/±5% underlying move
   - Delta band with automatic hedging
   - Stress tests at underlying -10%/-20% with IV +20/+50 points, which must stay within a hard NAV loss limit
3. **Assignment and expiry handling:**
   - Prefer cash-settled European index options (SPX/XSP, Deribit) to avoid early assignment and dividend-driven early exercise of short calls.
   - For American single-stock/ETF options: close short legs before ex-dividend dates and at expiry, monitor pin risk, and close or roll before the final hour on expiration day.
   - Reconcile positions daily for unexpected assignments.
4. **0DTE:** Gamma is extreme, so use small fixed max-loss sizing, hard stop times and no overnight exposure.
5. **Margin:** Keep large excess buying power (e.g., use ≤50% of available margin). Model broker margin changes and portfolio-margin vs Reg-T differences.
6. **Kill switches:** Daily loss limit, VIX/IV-regime filter (reduce short vol when VIX term structure inverts), max orders per minute, and human approval for any order above a size threshold.
7. **LLM role:** The LLM proposes. A deterministic risk engine validates greeks/limits and executes. Paper-trade first on Alpaca/Tradier/tastytrade sandbox or Deribit testnet.

### Gaps
- No primary source retrieved quantifying 0DTE short-premium P&L distributions or 0DTE impact on intraday market stability (academic results are mixed; not fetched).
- No sourced data on crypto VRP magnitude or on documented crypto-options blowups.
- No sourced evidence on dispersion trading returns, or on covered-call (BXM) performance versus PUT, in this session.
- Broker-specific margin rules (Reg-T vs portfolio margin, Deribit portfolio margin) were not retrieved.

## 5. MCP servers and LLM-agent projects for options trading

### Takeaway
Alpaca ships an official MCP server with options-chain and options order tools. Tradier- and Alpaca-backed read-only chain MCP servers exist, and tastytrade reportedly released a self-hosted official MCP in 2026. IBKR MCP options are community projects of uneven maintenance. Only a few MCP servers (Alpaca, Public, Tradier) reportedly support live options order execution.

### Cited Findings
- **Alpaca's official MCP server:**
  - Open-source; trades stocks, crypto and options via natural language.
  - Includes a `get_option_chain` tool.
  - Sources disagree on whether the chain includes greeks.
  — [Alpaca MCP docs](https://docs.alpaca.markets/us/docs/trading-api-mcp); [Lambda Finance MCP options 2026](https://www.lambdafin.com/articles/mcp-server-options)
- Only three servers support live options order execution: Alpaca, Public and Tradier — [Lambda Finance](https://www.lambdafin.com/articles/mcp-server-options); [Walnut best MCP servers](https://walnutinvest.com/resources/best-mcp-servers-for-stock-trading)
- **options-chain MCP (blake365):** Read-only research server backed by Tradier or Alpaca. `find-options-chain` filters to strikes near spot with real volume/bid/ask, and includes greeks/IV if the provider supplies them. It cannot trade — [GitHub blake365/options-chain](https://github.com/blake365/options-chain); [Glama listing](https://glama.ai/mcp/servers/blake365/options-chain)
- **IBKR MCP (kelvingao, community):** Account tracking, greeks calculations, chain analysis and playbook-based risk adjustments. Low maintenance rating — [Glama option chain MCP servers](https://glama.ai/mcp/servers?query=option+chain)
- **tastytrade:** An official self-hosted MCP server was reportedly released September 2026 (single source). A community tastytrade-mcp with `get_option_chain` exists — [Walnut MCP brokerage comparison](https://walnutinvest.com/resources/mcp-connectors-for-brokerages-compared); [TraderWAI best MCP servers](https://traderwai.com/en/best-mcp-servers-for-trading)
- Some aggregators (Walnut) offer read-only connections to Robinhood, Schwab, Fidelity, Vanguard and IBKR. Another source claims IBKR launched a first-party connector in 2026. This conflicts with the read-only community-project picture — [Walnut](https://walnutinvest.com/resources/mcp-connectors-for-brokerages-compared)
- Curated map of 450+ open-source trading projects, including options and AI-agent projects — [awesome-open-source-trading](https://github.com/jinliyl/awesome-open-source-trading)

### Inferences
- For an autonomous desk, MCP servers are best used for read/research tools (chains, greeks, positions). Order placement should go through the desk's own risk-checked execution layer, not directly via an LLM-invoked MCP order tool, given the blowup lessons in section 4.
- Background knowledge: Deribit has no official MCP, but its JSON-RPC/WebSocket API (and ccxt) is simple to wrap as MCP tools.

### Gaps
- Could not verify the official tastytrade MCP release or an IBKR first-party MCP connector against primary sources.
- No evaluation found of LLM agents' actual options-trading performance; published agent projects report backtests or demos only.
