# Quant trading stack for systematic retail/prop FX (spot and CFDs), for an autonomous LLM-driven Python desk

Research date: 2026-11-30. Method note: 17 tool calls (searches plus attempted fetches). Direct fetches of nfa.futures.org, mql5.com and bis.org failed because the session's network allowlist blocks them, so several primary-source checks could not be done. Points marked **[background, unverified this session]** come from prior knowledge and should be checked before use. Everything else has an inline source.

---

## 1. Brokers with programmatic APIs and demo accounts, plus EU (Italy) and US availability and regulatory constraints

### Takeaway
For an Italian/EU resident, the practical API routes are IBKR (via its Irish/EU entity; TWS/IB Gateway with ib_async, or the Client Portal Web API), Saxo OpenAPI (REST plus WebSocket, free SIM environment), cTrader Open API through EU-regulated cTrader brokers such as Pepperstone EU, MT5 through any EU MT5 broker (the Python package is Windows-only), and Dukascopy JForex. OANDA's v20 REST API is the best fit for a US resident, but its European clients reportedly lost "normal" v20 API access after the move to OANDA TMS (status unclear). Alpaca does not offer FX. EU retail is capped by ESMA at 30:1 on majors with a 50% margin close-out and negative balance protection. US retail runs under CFTC/NFA rules, including NFA Rule 2-43(b) (FIFO, which effectively bans hedging), and only CFTC/NFA-registered RFEDs/FCMs can serve US retail.

### Cited Findings

**OANDA**
- FTMO (a Czech prop-trading firm) completed its acquisition of OANDA from CVC on 1 December 2025 after final regulatory approval in November. FTMO paid more than CZK 8.79bn (about USD 422m) according to its annual filings — [OANDA press release](https://www.oanda.com/group/press-release/oanda-acquired-by-ftmo/); [Finance Magnates](https://www.financemagnates.com/forex/ftmo-paid-422-million-for-oanda/); [FTMO/OANDA release](https://ftmo.oanda.com/press-release/ftmo-completes-acquisition-of-oanda-from-cvc/)
- On 2 March 2026 OANDA moved its OANDA Prop Trader business into the FTMO Group so OANDA could "refocus on its core brokerage operations". The transition ended 31 March 2026. FTMO founders Otakar Šuffner and Marek Vašíček became co-CEOs of OANDA, and Gavin Bambury stepped down. FTMO says the two firms continue to operate independently — [Finance Magnates](https://www.financemagnates.com/forex/oanda-transitions-prop-trading-clients-to-ftmo-as-brokerage-refocuses/); [OANDA Prop Trader notice](https://proptrader.oanda.com/en/lab-education/oanda-views/oanda-prop-trader-ftmo-group)
- In Dec 2017 OANDA restricted API trade execution from third-party platforms for European accounts. TradingView integration for OANDA's European clients returned only in April 2021 — [Finance Magnates](https://www.financemagnates.com/forex/brokers/oandas-european-clients-regain-full-access-to-tradingview/)
- OANDA Europe Markets Ltd (the Malta entity that served EU clients) closed on 17 March 2023, and clients were moved toward OANDA's TMS platform — [OANDA OEM clients page](https://www.oanda.com/eu-en/oem-clients); [OANDA press release "new approach to operations in Europe"](https://www.oanda.com/group/media-center/press-releases/new-approach-to-operations-in-europe)
- User report (not official): in Europe "it's no longer possible to use the 'normal' OANDA API" because customers were moved to OANDA TMS, which reportedly has no API — [QuantConnect forum](https://www.quantconnect.com/forum/discussion/15621/trading-forex-in-europe-with-which-broker/)
- OANDA Europe Limited's terms of business became effective 1 July 2025 — [legal.oanda.com](https://legal.oanda.com/oel/fxtrade_customer_agreement_oel/en)
- OANDA (US) publishes education material on how the NFA FIFO rule constrains Expert Advisors and automated strategies, which confirms FIFO enforcement on its US accounts — [OANDA US](https://www.oanda.com/us-en/skills-and-insights/education/trading-asset-classes/forex/nfa-fifo-rule-challenges-expert-advisors/)

**Interactive Brokers**
- IBKR's own TWS API docs say ib_insync "is built using a legacy release of the TWS API and is no longer updated". They recommend migrating to **ib_async**, a modernised implementation by a former developer. IBKR "cannot provide coding assistance for the package" and advises using the direct TWS API "whenever possible" — [IBKR TWS API docs](https://www.interactivebrokers.com/docs/tws-api/doc/third-party-api-platforms/non-standard-tws-api-languages-and-packages/ib-insync-and-ib-async)
- ib_insync's author, Ewald de Wit, died in March 2024. ib_async is maintained at github.com/ib-api-reloaded/ib_async, needs Python 3.10 or later, and implements the IB protocol itself, so the official `ibapi` package is not required — [ib_async GitHub](https://github.com/ib-api-reloaded/ib_async); [PyPI](https://pypi.org/project/ib_async)
- IBKR publishes an FAQ on how the ESMA investor protection measures (leverage caps, CFD restrictions) affect accounts at its EU entities — [IBKR FAQ](https://www.interactivebrokers.com/support/faq/content/esma-investor-protection-measures-impact-38456616)

**cTrader Open API (Pepperstone, IC Markets and other cTrader brokers)**
- Open API works with both demo and live cTrader accounts, and Spotware advises building on demo first. An app with trading permission can do anything on a live account that the user could do — [cTrader Open API FAQ](https://ctrader.com/faq/open-api)
- The official Python SDK is **OpenApiPy** (pip `ctrader-open-api`). It is Twisted-based and asynchronous, uses Protobuf messages, and offers a Live/Demo host choice — [GitHub spotware/OpenApiPy](https://github.com/spotware/OpenApiPy); [docs](https://spotware.github.io/OpenApiPy)
- A 2022 forum user with an IC Markets demo account got a "TRADE permission required" error via Open API, although FIX worked on the same account. A later reply said IC demo worked fine — [cTrader community](https://community.ctrader.com/forum/connect-api-support/37804/)
- Pepperstone EU offers cTrader, including cTrader Automate (C#), with live or demo accounts — [Pepperstone EU](https://pepperstone.com/en-eu/trading-platforms/platforms/ctrader)

**Saxo OpenAPI**
- Saxo OpenAPI is an HTTP/REST web API with WebSocket streaming. Saxo also offers a separate FIX route for institutional/HFT clients — [Saxo API page](https://home.saxo/en-gb/platforms/api); [developer.saxo](https://www.developer.saxo/openapi)
- The Simulation (SIM) environment is "a copy of our live environment with a simulated $100,000 account value" and is free to sign up for. 24-hour tokens from the Developer Portal work only for SIM. Live requires an OAuth app — [Saxo OpenAPI environments](https://developer.saxobank.com/openapi/learn/environments)

**FXCM**
- FXCM's REST API is web-based (Socket.IO/WebSocket) and was built for algo trading. The official Python wrapper is **fxcmpy**. REST access is enabled by default on demo accounts, while live users must email api@fxcm.com to have it enabled — [FXCM API docs](https://fxcm-api.readthedocs.io/en/latest/fxcmpy.html); [REST spec](https://fxcm-api.readthedocs.io/en/latest/restapi.html). Caution: this documentation dates from about 2018–2020, and current retail availability was not verified.

**MetaTrader 5**
- Several MT5 MCP servers are listed on PyPI/GitHub. One (vincentwongso/mt5-trading-mcp) claims "Windows and Linux (via Docker)" support, which points to the usual workaround for the Windows-only MT5 terminal — [PyPI mt5-trading-mcp](https://pypi.org/project/mt5-trading-mcp/1.3.1/)

**Alpaca**
- No evidence that Alpaca offers FX trading. Its "Local Currency Trading API" (GBP, CHF, EUR, CAD) lets partners display US stocks in local currency. Alpaca says explicitly that it "is not Forex Trading" and that its data must not be repurposed for FX — [Alpaca support FAQ](https://alpaca.markets/support/local-currency-trading-faq); [Alpaca blog](https://alpaca.markets/blog/offer-us-stocks-in-your-native-currency-with-alpacas-local-currency-trading-api/)

**EU / Italy regulation (ESMA, CONSOB)**
- In 2018 ESMA set retail CFD leverage limits from 30:1 down to 2:1 depending on the underlying. The 30:1 cap applies to major currency pairs. The package also includes a 50% margin close-out rule per account (based on 50% of initial margin across all open CFDs), negative balance protection, and a standardised risk warning showing the provider's % of losing retail accounts — [ESMA press release](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options); [FCA statement](https://www.fca.org.uk/news/statements/fca-statement-esma-temporary-product-intervention-retail-cfd-binary-options/printable/print); [ESMA Q&A](https://www.esma.europa.eu/sites/default/files/library/esma35-36-1262_technical_qas_product_intervention.pdf)
- CONSOB hosts the ESMA product-intervention document (ESMA35-43-1000) on its own site. No Italy-specific additions were found — [CONSOB copy](https://www.consob.it/documents/1912911/1970971/esma35_43_1000.pdf/6dc9bc30-c528-09dc-9430-398c8df4c3af)

**US regulation (CFTC/NFA)**
- NFA Compliance Rule 2-43(b) requires FIFO closing of positions, which effectively removes hedging (holding offsetting positions in the same pair). It mostly hits automated strategies that scale in or out, and it applies per account — [NFA rulebook](https://www.nfa.futures.org/rulebook/rules.aspx?Section=4); [OANDA US on FIFO](https://www.oanda.com/us-en/trade-tap-blog/trading-knowledge/the-nfas-fifo-rule-challenges-solutions-forex-expert-advisors); [FXStreet 2009](https://www.fxstreet.com/education/the-new-nfa-regulation-200906290200)
- The CFTC's 2010 final retail forex rules (75 FR 55410) require RFEDs/FCMs to collect minimum security deposits to "prudentially limit the leverage available to retail customers". Before NFA's Feb 2009 amendments, firms offered 200:1 to 700:1 leverage — [CFTC final rule](https://www.cftc.gov/LawRegulation/FederalRegister/finalrules/2010-21729.html)

### Inferences
- **Recommended paths by jurisdiction**
  - **Italy/EU:** use IBKR (EU entity) or Saxo for a robust, regulated REST/socket API. Use cTrader Open API (Pepperstone EU, IC Markets EU) for a CFD broker with a Linux-friendly, Protobuf-based API. MT5 needs a Windows VM or a Wine/Docker bridge.
  - **US:** OANDA v20 (US entity) is the simplest. IBKR US is the second option. cTrader and MT5 brokers are generally not available to US retail.
- OANDA's ownership change under FTMO, a prop-trading firm, plus the 2026 refocus on "core brokerage" means the API roadmap and EU access may change. Check OANDA EU API availability for Italy directly before designing around v20.
- For an LLM-driven desk, the cleanest Linux-native APIs are OANDA v20 (REST/JSON plus HTTP streaming), Saxo OpenAPI (REST/WebSocket) and cTrader Open API (TCP/WebSocket plus Protobuf). IBKR needs a running TWS or IB Gateway process (Java, daily restarts and 2FA). MT5 needs a running Windows terminal.
- The US FIFO and no-hedging rules mean a multi-strategy desk sharing one account must net positions per pair at the portfolio level, or use separate sub-accounts.
- **[background, unverified this session]**
  - OANDA v20 endpoints: `api-fxpractice.oanda.com` / `api-fxtrade.oanda.com` for REST, `stream-fxpractice` / `stream-fxtrade` for streaming. Up to 5,000 candles per request. Free practice accounts.
  - US retail leverage caps are 50:1 on majors and 20:1 on others (2% / 5% security deposit under CFTC Reg 5.9 and NFA rules).
  - ESMA's limits also set 20:1 for non-major FX pairs, gold and major indices. The ESMA measures were made permanent nationally by each NCA, CONSOB included, from 2019.
  - IBKR IdealPro needs roughly USD 25k-equivalent orders for interbank-quality pricing; smaller orders route as odd lots. US residents trade spot FX at IBKR; EU retail at IBKR's EU entities trade spot FX plus FX CFDs.
  - FXCM left the US in 2017 after CFTC/NFA action.
  - Dukascopy serves EU clients via Dukascopy Europe (Latvia) and offers a Java JForex SDK with demo accounts.
  - LMAX Global (FCA/CySEC) offers FIX/Java APIs but targets professional and institutional clients and is not available to US retail.

### Gaps
- Could not confirm whether OANDA Europe/TMS accounts for Italian residents currently have v20 REST API access (only a user forum report). OANDA's developer and EU help pages need checking.
- Could not fetch NFA/CFTC primary text (network blocked) to confirm the exact 50:1 / 20:1 leverage and 2% / 5% deposits.
- No current (2026) source was found on LMAX retail API access, FXCM's 2026 API status and EU entity, Dukascopy JForex for Italy, or IBKR IdealPro minimums.
- The MT5 Python package's Windows-only requirement could not be fetched from mql5.com (blocked). It is well known, but not cited here.
- No source was found on Pepperstone/IC Markets restrictions for Open API on EU entities, or on whether cTrader brokers accept US clients.

---

## 2. Historical and real-time data sources (tick and bars, macro, economic calendars)

### Takeaway
Free tick-level FX history is available from Dukascopy (from about 2003, many community Python downloaders) and HistData.com (tick and M1, personal/educational use only, no redistribution). Polygon.io has been renamed Massive (Oct 2025) and still offers FX aggregates and streaming, but current prices need verifying. Trading Economics has a proper REST and WebSocket economic-calendar API. No official ForexFactory or FXStreet APIs were found. FRED (macro) and broker candles (OANDA, IBKR) fill the rest.

### Cited Findings
- **Dukascopy**
  - Python/CLI downloaders include `duka` (tick ranges per symbol), `tickterial` (a local caching API server), `dukascopy-python` (`dukascopy_python.fetch` returns pandas), `dukascopy-node`, and a Rust `dukascopy-fx` crate.
  - Coverage is high-precision tick data for many FX pairs and metals back to 2003.
  - Sources: [duka](https://github.com/fagan2888/duka); [tickterial](https://pypi.org/project/tickterial/1.1.0/); [forex-data-ingestion-free-dukascopy](https://github.com/frostyalce000/forex-data-ingestion-free-dukascopy); [dukascopy-fx](https://docs.rs/crate/dukascopy-fx/0.3.0)
- **HistData.com:** free tick and 1-minute FX data, loadable via `histdata-fetcher` and `histdata` on PyPI. Free for personal and educational use, with redistribution restrictions — [histdata-fetcher](https://libraries.io/pypi/histdata-fetcher); [histdata PyPI](https://pypi.org/project/histdata/1.0); a pre-packaged M1 dataset is at [philipperemy/FX-1-Minute-Data](https://github.com/philipperemy/FX-1-Minute-Data)
- **Massive (formerly Polygon.io)**
  - Polygon.io became Massive on 30 Oct 2025. `api.polygon.io` keeps working for an extended period alongside `api.massive.com`, and existing accounts and APIs are unchanged — [Massive blog](https://massive.com/blog/polygon-is-now-massive); [FISD](https://fisd.net/polygon-io-is-now-massive)
  - Free accounts get end-of-day FX data — [Massive blog](https://www.massive.com/blog/free-forex-accounts-update)
  - A third-party catalog lists "Forex Starter" at about USD 29/month (2024–25 schedule), unverified — [apis.io](https://apis.io/plans/polygon/polygon-plans-pricing/)
- **Trading Economics**
  - Calendar REST endpoint at `api.tradingeconomics.com/calendar` with country and date-range filters, client-key auth, and JSON/CSV/XML output — [TE docs](https://docs.tradingeconomics.com/economic_calendar/snapshot); [TE API](https://tradingeconomics.com/api)
  - A WebSocket stream of live calendar releases — [TE streaming](https://docs.tradingeconomics.com/economic_calendar/streaming)
  - Plans are paid (single-user or multi-user) — [TE pricing](https://it.tradingeconomics.com/api/pricing.aspx)
- **Benzinga** offers an economic calendar API (XML/JSON) as an alternative — [Benzinga](https://benzinga.com/apis/cloud-product/economic_calendar)
- **FXCM** and **Saxo** APIs also serve historical candles (FXCM through the REST/fxcmpy wrapper) — [FXCM REST](https://fxcm-api.readthedocs.io/en/latest/restapi.html)

### Inferences
- **Suggested data stack for backtesting**
  - Dukascopy ticks (free, deep history) for microstructure and spread modelling. Dukascopy quotes are ECN-like bid/ask, so they need a broker-specific spread adjustment.
  - Broker candles (OANDA v20, IBKR `reqHistoricalData`) for bars matching the live venue.
  - FRED for policy rates and macro (useful for carry signals).
  - The Trading Economics API for an event calendar the LLM agent can query.
- Scraping ForexFactory carries ToS and fragility risk for an autonomous system. Prefer a licensed calendar API.
- HistData's licence (personal/educational only) may not cover a commercial or prop desk.

### Gaps
- No search results on **TrueFX**'s current status (free tick data from Integral, registration required — unverified).
- Massive's current FX plan prices and limits were not verified.
- No official API found for **ForexFactory** or **FXStreet** economic calendars.
- Twelve Data FX coverage and pricing was not researched in time.
- FRED API details were not fetched. **[background]** FRED is free with an API key and serves rates such as DFF and IR3TIB01*.
- The Dukascopy data licence terms were not verified.

---

## 3. Open-source frameworks and MCP servers for FX

### Takeaway
NautilusTrader is the most production-grade open-source engine (Rust core, Python API) and has a stable Interactive Brokers adapter. No OANDA adapter was found in its integration list. Several community MCP servers exist for MetaTrader 5, which makes MT5 the easiest "LLM-to-broker via MCP" route today. No OANDA-specific MCP server turned up. freqtrade is crypto-only (ccxt) and not suitable for FX.

### Cited Findings
- NautilusTrader is described as a "production-grade Rust-native trading engine with deterministic event-driven architecture". Its integrations span crypto venues, traditional markets (FX, equities, futures, options) and betting exchanges — [PyPI nautilus_trader](https://pypi.org/project/nautilus_trader/); [Integrations docs](https://nautilustrader.io/docs/latest/integrations)
- The NautilusTrader IB adapter connects to TWS or IB Gateway via the TWS API, ships in the base Python package (no extra), and includes Docker gateway support — [Nautilus IB docs](https://nautilustrader.io/docs/nightly/integrations/interactive_brokers/)
- Named integrations seen include Betfair, Binance, BitMEX, Bybit, Databento, Deribit, Hyperliquid, Kraken, Kalshi, OKX and dYdX. No OANDA adapter was seen — [Nautilus integrations](https://nautilustrader.io/docs/latest/integrations)
- **MT5 MCP servers**
  - `ariadng/metatrader-mcp-server` (pip `metatrader-mcp-server`; trades require enabling algo trading in the terminal) — [PyPI](https://pypi.org/project/metatrader-mcp-server/)
  - `amirkhonov/metatrader5-mcp` — [PyPI](https://pypi.org/project/metatrader5-mcp/)
  - `vincentwongso/mt5-trading-mcp` (consent and audit safety layer; Windows, or Linux via Docker) — [PyPI](https://pypi.org/project/mt5-trading-mcp/1.3.1/)
  - `meta-trader-mcp` (claims cross-platform, with backtesting) — [PyPI](https://pypi.org/project/meta-trader-mcp/)
  - `leeroyanesu/metatrader-mcp-server` — [GitHub](https://github.com/leeroyanesu/metatrader-mcp-server)
  - An MQL5 article covers connecting AI agents to MT5 via MCP — [MQL5 article](https://www.mql5.com/en/articles/21905)
- The cTrader Python SDK (OpenApiPy) is official. A community client `ejtraderCT` (FIX-based) also exists — [OpenApiPy](https://github.com/spotware/OpenApiPy); [ejtraderCT](https://github.com/ejtraderlabs/ejtraderct)
- fxcmpy is the official FXCM Python wrapper — [fxcmpy docs](https://fxcm-api.readthedocs.io/en/latest/fxcmpy.html)

### Inferences
- **Suggested architecture**
  - NautilusTrader for event-driven backtest-to-live parity. Use the IB adapter, or write a thin custom adapter for OANDA v20 or cTrader.
  - vectorbt for fast vectorised research and parameter sweeps.
  - The LLM layer calls a custom MCP server wrapping the broker, with hard risk limits enforced outside the LLM.
- Community MCP servers for MT5 are young, single-maintainer projects. Audit the code and run them only on demo accounts first. Prefer servers with explicit consent and position-limit layers.
- **[background, unverified this session]**
  - QuantConnect LEAN supports OANDA and Interactive Brokers brokerages for FX, and its cloud ships FX data.
  - backtrader is popular but has seen little maintenance since about 2020–21; it has OANDA/IB stores (community forks such as `backtrader_ib_insync`).
  - zipline-reloaded (maintained by Stefan Jansen) is equity-calendar-oriented and awkward for 24x5 FX.
  - vectorbt has an open-source version and a paid PRO version.
  - The official MetaTrader5 Python package is Windows-only and talks to a locally running terminal via IPC; Linux setups use Wine plus RPyC bridges (e.g., `mt5linux`).
  - Community OANDA wrappers include `oandapyV20` and `v20` (official, older).
  - An IBKR MCP server (community) may exist but was not confirmed.

### Gaps
- Could not verify whether a maintained **OANDA MCP server** or **IBKR MCP server** exists (searches returned only MT5 servers).
- Could not confirm whether NautilusTrader's IB adapter supports IDEALPRO FX spot, though it is likely through standard IB contracts.
- The LEAN, backtrader, vectorbt and zipline-reloaded statements above were not verified with 2026 sources.

---

## 4. Strategies with evidence, and transaction-cost realities

### Takeaway
The academic evidence is strongest for carry and cross-sectional momentum as distinct FX factors. Menkhoff, Sarno, Schmeling and Schrimpf find momentum returns are high and "largely unrelated" to carry. But momentum is not robust across very long histories (back to 1788), and much of the profit sits where transaction costs and limits to arbitrage bite. For retail, the edge is eaten mainly by spreads, swap/rollover markups and slippage around news. Carry carries crash risk, and weekend and event gaps break stop-loss assumptions.

### Cited Findings
- "Currency Momentum Strategies" (BIS WP 366, later in the *Journal of Financial Economics*, 2012) reports that currency momentum gives high returns largely unrelated to carry-trade returns. The returns are not systematically related to business-cycle, liquidity, carry or volatility risk factors. The authors attribute the profits to transaction costs and limits to arbitrage, and note characteristics similar to equity momentum — [BIS WP 366](https://www.bis.org/publ/work366.pdf); [JFE version PDF](https://faculty.washington.edu/ss1110/IF/Sarno%20Currency%20Momentum%20JFE%20%281%29.pdf)
- A study using FX data back to 1788 finds currency momentum produced positive returns only in the latter half of the sample, and panel regressions fail to detect a momentum effect overall — [Chen, "Currency Investing Throughout History"](https://www.wu.ac.at/fileadmin/wu/d/ri/isk/VSFX_2020/1_2a_Chen_FX_History_20200624.pdf)
- Daniel, Hodrick and Lu find that dollar-neutral carry trades have insignificant abnormal returns, while the dollar-exposure component of carry earns significant abnormal returns with little skewness — [NBER w20433](https://www.nber.org/system/files/working_papers/w20433/w20433.pdf)
- Related work by Menkhoff et al. and others links carry and currency risk premia to macro fundamentals — [Sarno et al. "Currency Risk Premia and Macro Fundamentals"](https://faculty.washington.edu/ss1110/IF/Sarno%20Currency%20Risk%20Premia%20and%20Macro%20Fundamentals%202013%20(1).pdf)
- In the US, FIFO (NFA 2-43(b)) forces strategies that scale in or out, or hedge, to restructure, which affects automated execution logic — [OANDA US](https://www.oanda.com/us-en/skills-and-insights/education/trading-asset-classes/forex/nfa-fifo-rule-challenges-expert-advisors/)
- ESMA's 50% margin close-out rule means a leveraged retail CFD account can be force-liquidated across all positions during gaps or spikes — [FCA statement](https://www.fca.org.uk/news/statements/fca-statement-esma-temporary-product-intervention-retail-cfd-binary-options/printable/print)

### Inferences
- **Strategy shortlist for an LLM desk**
  - **Systematic carry:** G10 cross-sectional, rank by rate differentials from FRED or the broker's swap rates, with a volatility/crash filter.
  - **Time-series trend/momentum:** multi-week to multi-month lookbacks on G10 majors, where retail spreads are tightest.
  - **Mean reversion:** short-horizon, on crosses or range regimes. Highly sensitive to spread and slippage.
  - **Event-driven trading:** around calendar releases. Spreads widen and slippage spikes at releases, so the practical retail use is usually "flatten or reduce before high-impact events" rather than trading the print.
- The LLM should act as a supervisor, regime classifier or news filter over rules-based signals, not as the direct source of signals. The academic factor returns are modest, and fragile after costs.
- Retail carry differs from academic carry: CFD/spot brokers charge swap markups over interbank tom-next. Net carry is therefore smaller and can be negative on both sides of a pair. Backtests must use the broker's actual swap tables, not interest-rate differentials.
- **[background, unverified this session]**
  - FX trades about Sunday 17:00 to Friday 17:00 New York time. Rollover is booked at 17:00 NY, and the Wednesday rollover is usually triple (covering the weekend).
  - Weekend gaps (e.g., SNB Jan 2015) can jump over stops. ESMA negative balance protection caps EU retail losses at account equity, but US retail has no equivalent statutory protection.
  - Typical major-pair retail spreads are about 0.1–1.5 pips plus commission on ECN accounts.
  - Menkhoff et al. report momentum excess returns of up to about 10% p.a., concentrated in less liquid, higher-risk currencies. The magnitude could not be verified this session because bis.org was blocked.
  - Burnside et al. and Brunnermeier, Nagel and Pedersen document carry crash risk (negative skew, unwinds in risk-off).
  - Lustig, Roussanov and Verdelhan (2011) define the HML-FX carry factor.

### Gaps
- Exact return magnitudes and Sharpe ratios for carry and momentum (Menkhoff et al. tables) could not be fetched (bis.org blocked).
- No 2025–2026 evidence was gathered on post-cost retail performance of FX strategies, or on how carry has behaved since global rate normalisation.
- No source collected on actual 2026 broker spread, swap and commission schedules for OANDA, IBKR, Pepperstone or IC Markets.
- No source on news/event trading evidence (e.g., announcement-drift studies in FX).
- Network allowlist blocks: www.nfa.futures.org, www.mql5.com and www.bis.org need to be allowed for primary-source verification.
