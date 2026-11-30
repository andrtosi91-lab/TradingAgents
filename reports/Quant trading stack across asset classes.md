# Wrap TradingAgents in deterministic execution rails

Extending TradingAgents into an autonomous desk means building everything around the LLM graph, not changing the graph much. The best evidence from late 2026 shows LLM agents earn market beta, not alpha. A November 2026 benchmark found **no significant four-factor alpha in any of 91 simulations across 6 LLMs** ([arXiv 2611.19530](https://arxiv.org/html/2611.19530)). In the live Alpha Arena contests, most models lost money, several by more than 30% ([iWeaver](https://www.iweaver.ai/blog/alpha-arena-ai-trading-season-1-results/)). So the LangGraph agents should propose structured order intents. A non-LLM risk engine should validate and execute them, and it alone should hold the keys. Behind that engine sits one execution stack per asset class:

- **Crypto spot and perps:** CCXT plus NautilusTrader, on MiCA-licensed venues (Kraken, OKX EEA, Bybit EU) for an Italian resident.
- **Memecoins:** Jupiter Swap V2 plus Helius/Jito, gated by RugCheck/GoPlus safety checks, with an isolated signer and a small sleeve.
- **Options:** defined-risk structures only. IBKR for EU access to US index options, Alpaca/Tradier/tastytrade for US residents, Deribit (testnet first) for crypto.
- **Forex:** IBKR, Saxo or cTrader Open API in the EU; OANDA v20 in the US.

Validation runs through a vectorized research tier and an event-driven final tier, with Deflated Sharpe and PBO overfitting tests. Italy sets the compliance limits: **crypto gains are taxed at 33% from 2026**, only MiCA-authorised CASPs may serve Italians since **1 July 2026**, and DAC8 reporting began collecting data on **1 January 2026**. One finding should shape the project: tools matter less than turnover control, hard limits and honest out-of-sample testing. Strategy edges are thin everywhere (crypto carry has compressed, FX factors are fragile after costs, memecoin base rates are deeply negative), and LLM judgment has not been shown to add an edge.

## The model proposes, code disposes: why autonomy must live outside the LLM

The case for a deterministic shell starts with performance. **Alpha Arena Season 1** gave each frontier model $10,000 to trade crypto perps on Hyperliquid for 17 days. Qwen3 Max won with about **+22%** and DeepSeek made about +5%. GPT-5 lost about **63%**, Gemini 2.5 Pro about 57% and Claude Sonnet 4.5 about 31%, and exact figures differ between aggregators ([iWeaver](https://www.iweaver.ai/blog/alpha-arena-ai-trading-season-1-results/); [GNcrypto](https://www.gncrypto.news/news/qwen-wins-alpha-arena-season-1-with-22-percent-returns/); [Protos](https://protos.com/?p=108637)). Season 1.5 on US stock perps went worse: only **5 or 6 of 32 accounts finished positive**. Under the same prompt, Qwen placed **1,418 trades in a round while Grok 4.20 placed 158** ([ForkLog](https://forklog.com/en/ai-model-grok-4-2-triumphs-in-trading-tournament/)). Academic work that controls for look-ahead bias reaches the same verdict. In arXiv 2611.19530, market and style exposure explained a **median 78% of returns**, and agents trading without headlines earned about the same as agents trading with them ([arXiv 2611.19530](https://arxiv.org/html/2611.19530)). A companion paper found the only apparent edge came from a model that had probably memorized outcomes ([arXiv 2611.22177](https://arxiv.org/html/2611.22177v1)). A review of 75 LLM-trading papers found that about half deduct no transaction costs at all ([Aperiodic](https://blog.aperiodic.io/p/quant-reads-weekly-1-llm-trading-costs)). Three conclusions follow. Any TradingAgents backtest dated before the model's training cutoff is contaminated. The news analyst has to earn its place through ablation testing. And the gap between 1,418 and 158 trades shows that **turnover limits are the most important guardrail** for an LLM trader.

Security points the same way. An audit of options-trading agent servers found that the only built-in order gate was a dry-run confirmation token that **the same agent both mints and redeems** ([arXiv 2610.24289](https://arxiv.org/pdf/2610.24289)). An MCP tool-poisoning benchmark reports **attack success above 82%** for most models ([arXiv 2605.24069](https://arxiv.org/pdf/2605.24069)). The Princeton work on ElizaOS showed that fake conversation history planted in shared memory can trigger unauthorized crypto transfers, and prompt-level defenses failed to stop it ([arXiv 2503.16248](https://arxiv.org/html/2503.16248v1)). Knight Capital is the classic case of automation without an independent brake. Its router sent **more than 4 million orders in 45 minutes** while **97 warning emails** went unread, which led to the SEC's first Market Access Rule enforcement action ([SEC](https://www.sec.gov/news/press-release/2013-222)). The **October 10–11, 2025 crypto cascade** liquidated about **$19–20 billion in 24 hours**, and auto-deleveraging force-closed *profitable* hedge legs on Binance, Bybit and Hyperliquid ([FTI Consulting](https://www.fticonsulting.com/insights/articles/crypto-crash-october-2025-leverage-met-liquidity); [insights4vc](https://insights4vc.substack.com/p/inside-the-19b-flash-crash)). Hedges on one venue therefore cannot count as protection for positions on another.

For the codebase, this means TradingAgents already has most of the "proposal" half. The local checkout has five analysts, bull and bear researchers, a trader, three risk debaters and a portfolio manager. Upstream, approved orders still go to a simulated exchange, with no broker connected ([notatechguy](https://www.notatechguy.com/tradingagents-nears-100-000-github-stars-with-ai-trading-desk/)). The extension work breaks into five parts:

1. **Order intent.** The portfolio manager's output becomes a typed order-intent schema: instrument, side, quantity or target weight, limit price, maximum slippage and a rationale hash.
2. **Risk and execution service.** A separate process holds the only broker keys. It enforces per-trade notional and percent-of-equity caps, per-asset-class leverage caps, daily and weekly loss latches, symbol allowlists, order-rate and turnover caps, and stale-data checks. Position sizing belongs in this service too, using volatility targeting and fractional Kelly; these are practitioner conventions, not sourced findings.
3. **Data access for agents.** Analysts get read-only data tools only. Fetched news, social posts and token metadata are treated as untrusted text and summarized in nodes with no tool access, before anything that can call a tool sees them.
4. **Kill switch.** An independent watchdog can cancel all orders and flatten positions on a separate key, and it pages a human rather than sending email.
5. **Approval tiers.** Trades below a threshold auto-execute. Larger trades wait for async approval, for example a Telegram button. Withdrawals are impossible by API-key scope.

### MCP servers belong on the read side

The MCP ecosystem had matured by late 2026, but unevenly. These official, vendor-maintained servers exist:

- **Alpaca:** stocks, options and crypto. Paper trading by default; live needs `ALPACA_PAPER_TRADE=false`. About 65 tools, which can be cut down with `ALPACA_TOOLSETS` ([Alpaca docs](https://docs.alpaca.markets/docs/alpaca-mcp-server)).
- **CCXT:** 100+ crypto venues, run as `npx -y ccxt-mcp` ([CCXT docs](https://docs.ccxt.com/docs/mcp)).
- **Jupiter:** hosted trading MCP at mcp.jup.ag ([Jupiter](https://developers.jup.ag/docs/ai/trading-mcp.md)).
- **Birdeye:** beta, at mcp.birdeye.so ([Birdeye](https://docs.birdeye.so/docs/tutorial)).
- **Alpha Vantage:** remote server; the free key allows about 25 requests a day ([Alpha Vantage MCP](https://mcp.alphavantage.co/)).
- **FMP and Massive (formerly Polygon.io):** both listed as official, Massive's still flagged experimental ([Geekflare](https://geekflare.com/guides/best-financial-data-mcp-servers/); [mcpservers.org](https://mcpservers.org/servers/polygon-io/mcp_polygon)).

Interactive Brokers' official MCP connector rests on a single syndicated news report ([Webull news](https://www.webull.com/news/15305283409486848)). Hyperliquid, MetaTrader 5, TradingView and Yahoo Finance have community servers only. No OANDA or Deribit MCP server was found. The desk should give agents these servers for research, with execution tools disabled or toolsets restricted. That also reduces context-window cost: one tester loaded **133 tools from Alpha Vantage** alone ([Geekflare](https://geekflare.com/guides/best-financial-data-mcp-servers/)). Every order should go through the desk's own execution service.

## Four asset classes need four different stacks

The table below summarizes the recommended stack. The subsections give the evidence behind each row.

| Layer | Crypto spot/perps | Memecoins (on-chain) | Options | Forex |
|---|---|---|---|---|
| **Venue, Italy/EU** | Kraken, OKX EEA, Bybit EU (MiCA CASPs); Hyperliquid (terms bar US, not Italy) | Solana DEXs via Jupiter; Base via 0x/1inch/Uniswap | IBKR Ireland (US index options, Eurex); Deribit/OKX for crypto options (EU access unclear) | IBKR EU, Saxo OpenAPI, cTrader Open API (Pepperstone EU) |
| **Venue, US** | Coinbase (incl. perpetual-style nano futures), Kraken (CFTC perps) | Same DEXs; SEC staff view: typical memecoins not securities | Alpaca, Tradier, tastytrade, IBKR | OANDA v20, IBKR US |
| **Connectivity** | CCXT (Python) | Jupiter Swap V2, first-party SDKs, Helius RPC/LaserStream, Jito bundles | ib_async, broker REST, CCXT for Deribit | ib_async, Saxo REST/WS, OpenApiPy |
| **Engine** | NautilusTrader (backtest-to-live parity); Hummingbot for MM | Custom event-driven bot around a policy engine | NautilusTrader options or QuantConnect LEAN; QuantLib, py_vollib_vectorized | NautilusTrader (IB adapter); custom OANDA/cTrader adapter |
| **Data** | CCXT free feeds; Coinglass/Coinalyze; Tardis.dev for L2 replay | DexScreener, Birdeye, Bitquery streams, Helius webhooks | ThetaData or ORATS; Databento for OPRA ticks; Tardis for Deribit | Dukascopy ticks, broker candles, FRED, Trading Economics calendar |
| **Read-only MCP** | CCXT MCP | Birdeye, Jupiter (quotes only) | Alpaca, options-chain (Tradier/Alpaca) | Read-only MT5 server only on demo |
| **Hard rules** | Isolated margin; low leverage; external index marks; no cross-venue hedge credit | Safety gate on every buy; ≤0.5–1% of sleeve per trade; slippage ceiling; burner wallet | Defined-risk only; greek and stress caps; cash-settled European preferred | Size for gaps; flatten before high-impact events; US FIFO netting |

### Crypto CEX: CCXT for reach, NautilusTrader for fidelity, MiCA for venue choice

**CCXT** handles connectivity. It is MIT-licensed, has about 45k stars, supports 105 exchanges, and exposes REST and WebSocket APIs ([GitHub ccxt](https://github.com/ccxt/ccxt)). That makes it easy to call from LangGraph tools. **NautilusTrader** is the strongest fidelity engine. It has a Rust core, is LGPL-3.0, has about 32k stars, and runs the same code event-driven from backtest to live. Its adapters are marked stable for Binance, Bybit, OKX, Coinbase, Kraken, Hyperliquid and dYdX. The catch is that **v2 is still a release candidate and its API differs from the 1.x line on stable PyPI** ([GitHub nautilus_trader](https://github.com/nautechsystems/nautilus_trader)). That churn is worth pinning around.

Three other frameworks have narrower roles:

- **Freqtrade** (about 57k stars) is the fastest route to a complete bot, with ML through FreqAI. It is a monolith, however, and better used as a reference than as an embedded component ([GitHub freqtrade](https://github.com/freqtrade/freqtrade)).
- **Hummingbot** suits market making. Its **Condor** harness explicitly connects "LLM-powered decision-making to deterministic trade execution" ([GitHub hummingbot](https://github.com/hummingbot/hummingbot)), which validates the proposed architecture.
- **vectorbt** has no live trading, and its Commons Clause licence bars selling it as a product ([GitHub vectorbt](https://github.com/polakowo/vectorbt)).
- **backtrader** shows no dated activity since 2018 ([GitHub backtrader](https://github.com/mementum/backtrader)).

Venue choice now depends on regulation. As of October 2026, DefiLlama lists **29 MiCA-licensed exchanges covering Italy**, including Bybit EU, OKX EU and Kraken ([DefiLlama](https://defillama.com/mica/italy)). Binance reportedly withdrew its MiCA application in June 2026 and is winding down services in Italy, a situation described as fluid ([Cointelegraph](https://cointelegraph.com/news/new-licenses-issued-eu-mica-grace-period-ends)). One unverified commercial source says perps for EU retail need MiFID permissions, which **Kraken and OKX hold but Bybit EU does not** ([Datawallet](https://www.datawallet.com/crypto/best-crypto-exchanges-italy)). Confirm this per entity before going live. Hyperliquid's terms exclude the US and Ontario, not Italy ([Hyperliquid terms](https://ht.xyz/terms-of-use)). Its REST budget is **1,200 weight per minute per IP**, plus address limits tied to cumulative volume ([Hyperliquid docs](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/rate-limits-and-user-limits)). US residents now have onshore perps: Coinbase's perpetual-style nano futures ([Decrypt](https://decrypt.co/331180/coinbase-opens-perpetuals-trading-us-customers?amp=1)), and Kraken's CFTC-regulated perps listed via Bitnomial since June 2026 ([Kraken](https://blog.kraken.com/product/kraken-derivatives-us/first-cftc-regulated-perpetual-futures-for-us-traders)).

Strategy expectations need resetting. Funding and basis carry was crypto's most robust trade, but its Sharpe ratio fell from **6.45 (2020–25) to 4.06 from 2024 onward** and turned negative in 2025, according to a paper read only through a search summary ([arXiv 2510.14435](https://arxiv.org/pdf/2510.14435)). The BIS finds the basis sometimes exceeds **40% a year** because arbitrage capital is limited ([BIS WP 1087](https://www.bis.org/publ/work1087.pdf)). Cross-exchange arbitrage is mostly illusory: **only 40% of the best opportunities survive costs** ([MDPI](https://www.mdpi.com/2227-7390/14/2/346)). For an LLM loop that takes seconds per decision, the realistic menu is:

- volatility-targeted trend following on liquid perps, with the LLM acting as a regime and event-risk overlay;
- delta-neutral carry, modelled with discrete funding payments and venue-failure risk;
- market making only as a deterministic Hummingbot or Nautilus executor whose parameters the agent tunes.

Data comes in tiers. CCXT's free OHLCV, funding and open-interest feeds come first. **Tardis.dev**, from about **$450 a month**, provides L2 order-book replay ([Coinranking](https://coinranking.com/blog/best-historical-crypto-data-apis/)). **Kaiko**, from about **$1,000 a month**, is the institutional reference source.

### Memecoins: the edge is filtering, not sniping

Base rates should drive the design. Solidus Labs classified about **98.6% of pump.fun tokens as rug pulls or pump-and-dumps** ([Solidus Labs](https://www.soliduslabs.com/reports/solana-rug-pulls-pump-dumps-crypto-compliance)). Graduation rates range from **0.2% to about 3%** depending on the measurement window ([The Block](https://www.theblock.co/news/defi/2026-07-29-pump-fun-token-graduation-rate-jumps-boost-changes-launch-incentives-409815); [PumpFunData](https://pumpfundata.com/blog/pumpfun-graduation-rate-analysis)). Bitquery found that **74% of large wallet gains could not be replicated by copy traders** ([KuCoin/Bitquery](https://www.kucoin.com/news/flash/bitquery-study-reveals-74-of-pump-fun-gains-cannot-be-replicated-by-copy-traders)). Between October 2025 and October 2026, sandwich bots extracted about **$29.7M**, and **96% of the attacks hit pump.fun's curve or PumpSwap** ([CryptoSlate](https://cryptoslate.com/solana-sandwich-bots-took-29-7-million-before-costs-bitquery-estimates/)).

Pump.fun dominates launch activity again, with **92.8% of Q3 2026 pre-graduation launchpad trading** ([Solana Compass](https://solanacompass.com/projects/bonk)). Graduated tokens migrate straight to PumpSwap ([The Block](https://www.theblock.co/post/347360/pump-fun-launches-dex-called-pumpswap-to-instantly-migrate-graduated-tokens)). The curve fee is reported at **1.25%**, but pump.fun has changed its fees at least three times, so any hard-coded figure will go stale ([MadeOnSol](https://madeonsol.com/blog/pumpfun-revenue-sharing-pumpswap-fees-creators)). An LLM desk cannot compete with snipers on latency. Its plausible niche is **post-graduation liquidity**, where migration instructions can be observed on-chain ([Bitquery](https://docs.bitquery.io/docs/examples/Solana/launchpad-raydium)) and safety and distribution filters have something to work on.

The execution and data stack has five layers:

- **Execution:** Jupiter's **Swap V2** (`/order` then `/execute` at api.jup.ag/swap/v2), which replaced the deprecated Ultra API ([Jupiter](https://developers.jup.ag/docs/swap/migration/ultra-to-order.md)).
- **Transaction landing:** Jito bundle tips sent separately from priority fees, with a 1,000–5,000 lamport floor depending on provider ([Helius](https://www.helius.dev/docs/sending-transactions/send-bundle)).
- **Streaming:** Helius, where **LaserStream gRPC requires the $499 Business tier** ([Helius pricing](https://www.helius.dev/pricing)).
- **Discovery:** DexScreener, with no API key and **300 requests per minute** ([DexScreener](https://docs.dexscreener.com/api/reference)), plus Birdeye or Bitquery.
- **Safety gate on every buy:** RugCheck's report endpoint, GoPlus structural flags and Honeypot.is sell simulation for EVM chains ([dev.to](https://dev.to/mrwizardlyloaf/how-to-detect-a-solana-honeypot-token-before-your-bot-buys-2cdf)).

Standard pump.fun tokens have no freeze authority by design. Their main risk is distributional (bundled supply, developers dumping), which static scanners catch poorly. Holder-concentration and bundle-detection checks therefore have to be computed in-house.

Supply-chain security is the second hard constraint. SlowMist traced a drained wallet to a GitHub pump.fun bot that exfiltrated `PRIVATE_KEY` ([Cointelegraph](https://cointelegraph.com/news/solana-trading-bot-github-malware-scam)). JFrog found **25 malicious npm and PyPI "MEV bot" packages** ([JFrog](https://research.jfrog.com/post/solana-fakefix/)), and OSV flags PyPI `solana-sniper-bot` as malware ([OSV](https://osv.dev/vulnerability/MAL-2026-13373)). The desk should build only on first-party SDKs and sign transactions in an isolated process. That process holds a burner wallet with a capped balance, and the LLM can never read the key. Token names and metadata are attacker-controlled strings, so they are also a prompt-injection channel. SendAI's Solana Agent Kit is useful as reference code, but its MCP quick start signs with a raw private key in the config ([solana-mcp](https://github.com/sendaifun/solana-mcp)).

### Options: defined risk, greek limits, and the PRIIPs wall

The volatility risk premium is real. Since 1990, S&P implied volatility has averaged about **19.3% against 15.1% realized**. Systematic put writing (Cboe PUT) had a maximum drawdown of about **−32.7%, against −50.9%** for the S&P 500 ([Bondarenko/Cboe](https://cdn.cboe.com/resources/education/research_publications/PutWriteCBOE19_v14_by_Prof_Oleg_Bondarenko_as_of_June_14.pdf)). Short-volatility blowups show the other side of the trade:

- **LJM** went from **$812M to $14M** in February 2018 ([Reuters/Yahoo](https://finance.yahoo.com/news/u-ljm-fund-lost-most-152828038.html)).
- **XIV** lost more than 90% in a single session ([ConvexTrade](https://convextrade.com/history/2018-volmageddon)).
- **OptionSellers.com** clients ended up owing about **$35.3M in debit balances**, losing more than 100% of their equity ([BusinessWire](https://www.businesswire.com/news/home/20181205005817/en/)).

0DTE reached **66.2% of SPX volume in July 2026** ([Cboe](https://ir.cboe.com/news/news-details/2026/Cboe-Global-Markets-Reports-Trading-Volume-for-July-2026/default.aspx)). An autonomous desk should therefore trade only defined-risk structures (spreads, condors, put spreads) sized by worst-case loss. Deterministic code should enforce portfolio vega, gamma and stress-scenario limits, and cash-settled European index options are preferred to avoid early assignment.

Broker choice depends on residency and on headless operation:

- **Alpaca** gives every paper account **Level 3 multi-leg options** ([Alpaca](https://alpaca.markets/blog/level-3-options-trading-now-available-with-alpacas-trading-api/)) and has an official MCP with `get_option_chain` ([Alpaca MCP](https://docs.alpaca.markets/us/docs/trading-api-mcp)).
- **Tradier** charges up to $0.35 per contract and has a sandbox.
- **tastytrade** reportedly uses non-expiring OAuth refresh tokens.
- **Schwab's** refresh token expires every **7 days**, which rules it out for unattended bots ([JorgAI](https://jorgai.com/blog/best-brokers-automated-trading-2026)).

For an Italian resident, PRIIPs is the barrier. IBKR blocks EEA retail clients from PRIIPs that lack a KID and lists options among them ([IBKR](https://www.interactivebrokers.com/support/faq/content/1117389637)). Whether Italian retail clients can trade US index options without professional status remains contradictory in the sources ([Freenance](https://freenance.io/comparisons/best-broker-for-options-trading-eu-2026/)). Eurex options, which come with KIDs, or elective-professional status are the clean routes. Crypto options mostly trade on **Deribit**, which Coinbase agreed to buy for about **$2.9B** ([CoinDesk](https://www.coindesk.com/business/2025/05/08/coinbase-buys-deribit-for-usd2-9b)). Italian access to Deribit is a post-MiCA grey zone.

Data and libraries:

- **Data:** ThetaData at about **$40–160 a month** with greeks and IV history ([FlashAlpha](https://flashalpha.com/articles/best-options-data-apis-2026)); ORATS for computed surfaces; Databento for raw OPRA ticks without greeks ([QuantVPS](https://www.quantvps.com/blog/options-data-api)).
- **Pricing:** py_vollib_vectorized for whole-chain IV. It has an open discount-factor issue, so validate it before use ([GitHub](https://github.com/marcdemers/py_vollib_vectorized)). QuantLib covers American options.
- **Backtesting:** NautilusTrader's options module, though its passive fill model does not simulate queue position ([Nautilus](https://nautilustrader.io/docs/nightly/concepts/options/)).

### Forex: fragile factors, broker APIs that differ by jurisdiction

The academic evidence for FX is the thinnest of the four asset classes. Currency momentum earns returns "largely unrelated" to carry, but the authors attribute the profits to transaction costs and limits to arbitrage ([BIS WP 366](https://www.bis.org/publ/work366.pdf)). Over data back to 1788, momentum appears only in the second half of the sample ([Chen](https://www.wu.ac.at/fileadmin/wu/d/ri/isk/VSFX_2020/1_2a_Chen_FX_History_20200624.pdf)). Dollar-neutral carry shows insignificant abnormal returns ([NBER w20433](https://www.nber.org/system/files/working_papers/w20433/w20433.pdf)). The realistic design is G10 carry and trend signals generated by rules, with the LLM acting as an event-risk filter that cuts exposure before high-impact releases. Carry backtests should use the broker's actual swap tables, because retail swap markups shrink or reverse the academic carry.

For an Italian resident, the API routes are:

- **IBKR:** ib_insync is unmaintained, and IBKR itself points users to **ib_async** ([IBKR](https://www.interactivebrokers.com/docs/tws-api/doc/third-party-api-platforms/non-standard-tws-api-languages-and-packages/ib-insync-and-ib-async)).
- **Saxo OpenAPI:** a free simulation environment with **$100,000** in demo funds ([Saxo](https://developer.saxobank.com/openapi/learn/environments)).
- **cTrader Open API:** the official OpenApiPy SDK, via EU brokers such as Pepperstone ([GitHub](https://github.com/spotware/OpenApiPy)).
- **MT5:** reachable through several community MCP servers, but it needs a Windows terminal. Use only read-only or demo setups ([GitHub](https://github.com/Cloudmeru/MetaTrader-5-MCP-Server)).

OANDA v20 is the simplest API for US residents. FTMO, a prop-trading firm, bought OANDA for about **$422M** in December 2025 ([Finance Magnates](https://www.financemagnates.com/forex/ftmo-paid-422-million-for-oanda/)). European OANDA users report losing normal v20 access after the move to TMS ([QuantConnect forum](https://www.quantconnect.com/forum/discussion/15621/trading-forex-in-europe-with-which-broker/)). Alpaca does not offer FX ([Alpaca](https://alpaca.markets/support/local-currency-trading-faq)).

Regulation shapes the risk code. In the EU, ESMA caps majors at **30:1**, closes out positions at **50% of margin**, and guarantees negative balance protection ([ESMA](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)). In the US, **NFA Rule 2-43(b) FIFO** effectively bans hedging within an account, so multiple strategies must net their positions per currency pair ([NFA](https://www.nfa.futures.org/rulebook/rules.aspx?Section=4)).

For data, Dukascopy provides tick history back to 2003 through community downloaders ([duka](https://github.com/fagan2888/duka)). HistData's licence covers personal use only ([histdata](https://pypi.org/project/histdata/1.0)). Trading Economics has a REST and WebSocket calendar API ([TE](https://docs.tradingeconomics.com/economic_calendar/streaming)) and is a better choice than scraping ForexFactory.

## Backtests must survive contamination, overfitting and costs

Validation has three layers, and LLM agents add a fourth.

**Selection bias.** The Deflated Sharpe Ratio corrects for multiple testing and non-normal returns ([SSRN 2460551](https://papers.ssrn.com/abstract=2460551)). The Probability of Backtest Overfitting, estimated with combinatorially symmetric cross-validation (CSCV), measures how likely the in-sample winner is to underperform out of sample ([SSRN 2326253](https://papers.ssrn.com/abstract=2326253)). Both need a log of every variant the agents or developers ever tried. TradingAgents' reflection loop generates variants implicitly, so it needs that log too.

**Engines.** Two tiers, with the event-driven tier running the same strategy code as live trading:

- vectorbt for fast parameter sweeps;
- NautilusTrader (or LEAN for options) for path-dependent validation of stops, margin, partial fills and liquidation.

**Costs.** These must be asset-specific:

- discrete perp funding payments;
- options bid-ask spreads;
- FX swap markups;
- DEX fees, priority fees, Jito tips and sandwich losses;
- survivorship of dead and rugged tokens, which dominate any memecoin universe.

**LLM contamination.** A run is only valid on data after the model's training cutoff, or on live paper trading. A growing set of benchmarks targets this problem: Look-Ahead-Bench ([arXiv 2601.13770](https://arxiv.org/pdf/2601.13770)), FinCutBench ([arXiv 2611.11588](https://arxiv.org/pdf/2611.11588)), and the randomized-replay check in 2611.19530.

Alpha Arena's format is a ready-made template for the final gate: identical prompt and capital, public wallets on Hyperliquid, every decision logged. No authoritative minimum paper-trading period was found. The common practice of one to three months, or about 100 trades, followed by going live at about 10% of target risk is a convention, not a standard.

## Italy's 33% crypto rate and MiCA venue rules set the operating envelope

**Licensing.** An individual trading their own capital needs no licence. This is consistent with MiFID II's own-account exemption, which was not re-verified against the directive text. The desk needs authorisation only if it manages other people's money, sells signals or runs a pool.

**Venues.** The Italian MiCA transition **ended 30 June 2026**. Consob and Banca d'Italia published the list of entities authorised from 1 July ([Consob](https://www.consob.it/web/area-pubblica/w/comunicato-stampa-congiunto-consob-banca-d-italia-del-30-giugno-2026)). The execution service should therefore keep a venue allowlist checked against the ESMA and Consob registers, and plan for a graceful wind-down if an offshore venue geo-blocks Italian users.

**DAC8.** Italy transposed DAC8 through **Legislative Decree 194/2025**. CASPs began collecting data from **1 January 2026**, and the first report to the Agenzia delle Entrate is due **30 June 2027** ([KPMG](https://kpmg.com/us/en/taxnewsflash/news/2026/07/tnf-italy-implementing-measures-for-dac8-under-carf.html)). The desk's ledger must reconcile with what exchanges report. Self-custodied DEX activity has no reporter, so the trader must self-report it.

**Tax.** Tax is where the asset classes diverge most:

- **Crypto:** gains realised from 2026 are taxed at **33%**. Euro-denominated MiCA EMTs stay at 26%. The **€2,000 exemption is gone** ([Fiscal Focus](https://www.fiscal-focus.it/quotidiano/il-quotidiano/articoli-fisco/cripto-attivita-2026-aliquota-al-33-ma-scatta-una-deroga-per-i-token-di-moneta-elettronica-in-euro,3,180507); [NT+ Fisco](https://ntplusfisco.ilsole24ore.com/art/criptoattivita-2026-aliquota-agevolata-gli-emt-e-nuovi-obblighi-isee-AI00hqp)). Holdings go in quadro W with **IVCA at 0.2%**, and losses carry forward **four years** ([Agenda Digitale](https://www.agendadigitale.eu/documenti/come-gestire-le-criptovalute-nella-dichiarazione-dei-redditi-le-regole-2025-e-2026/)).
- **FX, CFDs and options:** taxed at **26%** as redditi diversi. Losses offset only other redditi diversi, never dividends or fund income ([Fiscoinvestimenti](https://fiscoinvestimenti.it/tassazione-opzioni-derivati-2026/)).
- **Foreign brokers** such as IBKR or Saxo put the trader in the regime dichiarativo, with self-reporting in quadro RT ([InvestireOggi](https://www.investireoggi.it/trading-online-tassazione-nel-caso-di-broker-estero/)).

The 7-point gap between crypto and derivatives rates changes net returns enough that carry and trend strategies should be compared after tax. Whether crypto losses can offset derivatives gains was not confirmed and needs a commercialista.

**US comparison.** The US moved the other way. FINRA **abolished the Pattern Day Trader designation and its $25,000 minimum**, effective **4 June 2026** ([FINRA RN 26-10](https://www.finra.org/rules-guidance/notices/26-10)). Form 1099-DA adds cost basis for covered crypto acquired from 2026 ([IRS](https://www.irs.gov/instructions/i1099da)). Coinbase says the wash-sale rule does not currently apply to crypto ([Coinbase](https://help.coinbase.com/en/coinbase/taxes/forms-reports/1099da)), but it does apply to the stocks and options an automated system re-enters, so the US module needs a wash-sale tracker. On memecoins, SEC staff consider typical memecoins not to be securities, although fraud remains actionable ([SEC](https://sec.gov/newsroom/speeches-statements/staff-statement-meme-coins)). ESMA likewise places crypto-assets with no identifiable issuer outside MiCA Title II ([ESMA Q&A 2552](https://www.esma.europa.eu/publications-data/questions-answers/2552)). Market-abuse rules still apply on both sides of the Atlantic, so the desk must avoid wash trading and coordinated pump entries.

## Conclusion

Most of the build effort goes into plumbing and governance, not intelligence. TradingAgents' debate graph is already a capable proposal engine. What it lacks are the parts every documented failure points to: an execution service it cannot bypass, turnover and loss latches, isolated signing, read-only data tools, and validation that is honest about contamination. The asset classes also call for different autonomy levels. Liquid crypto perps and FX trend and carry can run nearly unsupervised within tight limits. Options need deterministic greek enforcement and defined risk, because their tail is where the documented blowups happened. Memecoins should stay a capped, experimental sleeve, because the base rates are hostile and the attack surface is the widest.

The most useful next experiment is ablation, not more tooling. Run the same deterministic core with and without the LLM overlay, on post-cutoff data and then on testnet, and keep the overlay only where it measurably cuts drawdown or turnover. If the November 2026 beta-not-alpha findings hold for this desk too, the LLM's best role is risk officer and event filter, not stock picker. Several key facts are still unsettled and should be re-checked at build time:

- Bybit EU's derivatives permissions;
- whether Italian retail clients can trade US index options without professional status;
- OANDA's EU API access;
- Nautilus v2's API stability;
- pump.fun's current fee schedule.
