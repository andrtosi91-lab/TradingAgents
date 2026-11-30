# Risk Management, Backtesting and Legal/Tax/Compliance for an Autonomous Multi-Asset Trading Desk (Italy-resident individual, US comparison)

Status as of 2026-11-30. Not legal or tax advice. Research method: about 15 web searches and fetches. Several primary-source domains (consob.it, fiscoinvestimenti.it, interactivebrokers.com) could not be reached from this research environment, so some Italian points rest on secondary press (Il Sole 24 Ore/NT+ Fisco, ItaliaOggi, Fiscal Focus, IPSOA, Fiscomania, Money.it, KPMG). Points marked **[prior knowledge, not re-verified]** come from background knowledge and were not checked against a source in this session. Check those before hard-coding them.

---

## 1. Risk management for automated systems: sizing, limits, kill switches, and lessons from automated-trading disasters

### Takeaway
The documented disasters share one pattern. An automated system kept doing something wrong faster than humans could react, either a stale or bad code path (Knight Capital) or leverage meeting thin liquidity and exchange auto-deleveraging (Oct 10–11, 2025). Hard pre-trade limits, independent kill switches and alerts that actually page someone matter more than sizing formulas. The sizing rules below (fractional Kelly, volatility targeting) are standard practitioner methods. They were not sourced in this session and are listed under Inferences.

### Cited Findings
**Knight Capital (Aug 1, 2012)**
- In the first 45 minutes of trading on Aug 1, 2012, a Knight router running "discontinued and incorrect code" sent more than 4 million orders into the market. Before the open, the system had sent 97 automated emails to employees flagging the error. Nobody acted on them because the emails "were not designed as system alerts". — [SEC press release 2013-222](https://www.sec.gov/news/press-release/2013-222)
- On Oct 16, 2013 the SEC settled with Knight for **$12 million**. This was the SEC's **first enforcement action under the Market Access Rule (Rule 15c3-5, adopted 2010)**. The order censured Knight, imposed a cease-and-desist and required an independent consultant to review controls. Knight's 2012 CEO certification had not stated that its risk controls complied with the rule. — [SEC press release 2013-222](https://www.sec.gov/news/press-release/2013-222); [WilmerHale client alert](https://www.wilmerhale.com/en/insights/client-alerts/knight-capital-settles-rule-15c3-5-violations-with-sec-agrees-to-pay-12-million)
- Trade press put the trading loss at about **$460 million**, which nearly bankrupted the firm. The figure did not come from the SEC press release. — [Finance Magnates](https://www.financemagnates.com/forex/regulation/a-costly-error-knight-capital-to-pay-12-million-to-sec-as-penalty-for-catastrophic-2012-trading-incident/)

**Crypto liquidation cascade, Oct 10–11, 2025**
- Forced liquidations totalled roughly **$19–20 billion in about 24 hours**. One account gives about $19.3B, around 87% of it longs, across more than 1.6M trader accounts. CryptoSlate reports about **$65B of futures open interest** wiped out across venues. — [FTI Consulting](https://www.fticonsulting.com/insights/articles/crypto-crash-october-2025-leverage-met-liquidity); [insights4vc](https://insights4vc.substack.com/p/inside-the-19b-flash-crash); [CryptoSlate](https://cryptoslate.com/weekend-crypto-black-friday-liquidation-cascade-what-actually-happened/)
- The trigger was US–China tariff news. Post-mortems put the cause in market structure. FTI says "high leverage and exchanges' automatic-deleveraging mechanisms turned this sell-off into a margin-driven liquidation spiral." — [FTI Consulting](https://www.fticonsulting.com/insights/articles/crypto-crash-october-2025-leverage-met-liquidity)
- Binance, Bybit and Hyperliquid all used **auto-deleveraging (ADL)**, which force-closed positions of some *profitable* traders. Hyperliquid's liquidation sequence runs order book first, then the HLP vault as backstop liquidator, then ADL. One source says more than $10B was force-closed on Hyperliquid. Binance reportedly relied heavily on its own spot price as the mark for certain collateral, and its bad-debt cover was reported at about $188M. These venue figures come from secondary sources and conflict with each other. — [insights4vc](https://insights4vc.substack.com/p/inside-the-19b-flash-crash); [CryptoSlate](https://cryptoslate.com/weekend-crypto-black-friday-liquidation-cascade-what-actually-happened/); [Medium engineering post-mortem](https://medium.com/@Alessandro_Greco/october-10-11-2025-anatomy-of-the-largest-crypto-flash-crash-and-what-it-teaches-engineers-risk-49ea96b6d1c2)
- A secondary analysis blames a collapse in market-maker liquidity. Treat that claim with caution. — [TradingView/Coinpedia](https://www.tradingview.com/news/coinpedia:a9beb70ce094b:0-19-billion-crypto-crash-shows-market-makers-can-also-break-the-market/)

**Retail leverage caps relevant to risk rules (EU)**
- ESMA's product intervention measures on retail CFDs, from Aug 1, 2018, set initial leverage caps of **30:1 for major FX pairs; 20:1 for non-major FX, gold and major indices; 10:1 for commodities other than gold and non-major equity indices; 5:1 for individual equities and other references; 2:1 for cryptocurrencies**. They also require a **margin close-out at 50% of minimum required margin**, per-account **negative balance protection**, a ban on trading incentives, and a standardised risk warning. — [ESMA final product intervention measures](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)
- ESMA's motivation included the January 2015 CHF de-peg, when retail clients ended up owing far more than their deposits. — [ESMA agrees to prohibit binary options and restrict CFDs](https://www.esma.europa.eu/node/84933)

### Inferences
These are proposed hard-coded rules. They follow from the incidents above and from standard practitioner practice. Except where a citation is given, they were **not sourced in this session**, and the parameter values are design choices.
- **Kill-switch hierarchy (from Knight):** (a) pre-trade checks on every order: max order notional, max order qty, price collar versus last/mid, for example ±2–5% for majors and wider for memecoins; (b) a per-strategy rate limit on orders per second and a cap on messages per minute; (c) a cap on order-to-fill ratio; (d) an independent watchdog process, outside the strategy process, that can cancel all orders and flatten positions over a separate API key and connection. Error states must *page* a human or halt trading, not only log or email. Knight's 97 ignored emails are the counter-example. Remove dead code and feature flags. Knight's failure involved discontinued code that was still deployable.
- **Deploy safety:** deploy to all nodes atomically with a version check. Start up in "reduce-only" mode, compare positions with the exchange before any new order goes out, and reconcile positions continuously. Halt if internal positions differ from exchange positions by more than a tolerance.
- **Drawdown circuit breakers (illustrative values):** daily loss above 2–3% of equity halts new entries for the day. Peak-to-trough drawdown above 10% halves risk budgets. Drawdown above 15–20% flattens everything and needs a manual re-arm. Use per-strategy breakers tied to that strategy's backtested max drawdown, for example halting when live drawdown exceeds 1.5× the backtest max drawdown, because a breach that large suggests the model is broken.
- **Position sizing:** fractional Kelly at ¼ to ½ of the Kelly fraction, f* ≈ μ/σ² for continuous returns. Kelly assumes the edge estimate is known, but backtested edges are inflated (see §2), so full Kelly is unsafe. Volatility targeting: size = (target vol × equity) / (instrument forecast vol), with an EWMA or GARCH vol estimate and a cap on the leverage multiplier. For memecoins, also cap position size as a percentage of 24h volume and of order-book depth within ±2%.
- **Exposure limits:** per-asset notional caps, per-asset-class gross and net caps, and a **portfolio stress test that sets correlations to 1** in a crash scenario. Oct 10–11 showed cross-asset crypto correlation converging and venue-level ADL that ignored hedges.
- **Crypto-specific rules (from Oct 10–11):** use isolated rather than cross margin for each risky position. Keep liquidation price at least N× ATR away. Do not count a hedge on one venue as protection for a position on another venue. Treat ADL as a risk that the profitable leg of a hedge gets closed. Mark collateral with external index prices rather than the venue's own spot. Cap leverage well below the venue maximum. ESMA's 2:1 retail crypto-CFD cap is a useful regulatory benchmark.
- **FX gap risk (from CHF 2015):** stop-losses do not guarantee fills. Size FX positions for gap scenarios, for example a 10–20% overnight move on pegged or managed currencies.
- **Flash crashes:** the May 6, 2010 flash crash (SEC/CFTC joint report, Sept 30, 2010) is the standard reference for liquidity evaporating in automated markets. **[prior knowledge, not re-verified this session]** Lesson: no market orders without price protection, and widen or halt quoting when spreads or volatility exceed thresholds.

### Gaps
- No primary source fetched on fractional Kelly or volatility targeting, for example Thorp, or Moreira & Muir "Volatility-Managed Portfolios". The recommended fractions are practitioner convention, not sourced here.
- Venue-level Oct 10–11, 2025 data (exact Hyperliquid and Binance liquidation totals, ADL counts) is secondary and conflicting. No official exchange post-mortem was fetched.
- No primary SEC/CFTC 2010 flash-crash report was fetched in this session.

---

## 2. Backtesting pitfalls and tools

### Takeaway
Multiple testing makes reported Sharpe ratios biased upward. López de Prado's Deflated Sharpe Ratio (DSR) and Probability of Backtest Overfitting (PBO, computed with CSCV) are the standard corrections, and a developer should compute both for every strategy before going live. Look-ahead bias, survivorship bias, and unrealistic fees, slippage and funding are the main implementation pitfalls.

### Cited Findings
- **Deflated Sharpe Ratio:** Bailey & López de Prado, "The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and Non-Normality", *Journal of Portfolio Management* 40(5), 94–107 (2014). It corrects for (1) selection bias under multiple testing and (2) non-normal returns (skew and kurtosis). — [SSRN 2460551](https://papers.ssrn.com/abstract=2460551)
- **Probability of Backtest Overfitting:** Bailey, Borwein, López de Prado & Zhu propose estimating PBO with **combinatorially symmetric cross-validation (CSCV)**. Published in *Journal of Computational Finance* 20(4) (2017). — [SSRN 2326253](https://papers.ssrn.com/abstract=2326253); [eScholarship copy](https://escholarship.org/content/qt4w1110bb/qt4w1110bb.pdf)
- An R implementation exists, the CRAN package `pbo`. — [pbo vignette](https://ftp.fau.de/cran/web/packages/pbo/vignettes/pbo.html)
- A companion paper, "Statistical Overfitting and Backtest Performance" (Bailey, Borwein, López de Prado, Ger, Sim, Wu), comes with an online tool. — [SSRN 2507040](https://papers.ssrn.com/abstract=2507040)

### Inferences
These are standard practice. Specific numbers are design choices **not sourced in this session**.
- **Required pipeline for every strategy:**
  1. Log every variant ever tried, so that N trials is known. DSR needs N and the variance of Sharpe ratios across trials.
  2. Compute DSR and require it to exceed 0.95 before going live.
  3. Compute PBO via CSCV over the matrix of all tested configurations and reject strategies with PBO above about 0.2–0.5. The threshold is a choice.
  4. Run walk-forward or anchored walk-forward with purged and embargoed splits (López de Prado's purged K-fold) whenever labels overlap in time.
- **Look-ahead bias:** use point-in-time data only. Common leaks are using the bar close to trade at that same close, restated fundamentals, index membership as of today, and timestamps not aligned across venues or time zones. Enforce "signal at t, fill at t+1 open or later" in code.
- **Survivorship bias:** delisted stocks and especially **dead or rugged tokens** must be in the universe. A memecoin backtest on tokens that still exist today is heavily biased because most tokens die.
- **Costs:** model taker and maker fees by tier, spread, market impact (square-root law or order-book replay), **perpetual funding payments every 8h or 1h**, borrow and financing costs, FX swap and rollover, options bid-ask (often the dominant cost), DEX gas fees, MEV and sandwich losses, and failed transactions.
- **Engines:** vectorized backtesters (e.g. vectorbt, pandas) are fast for parameter sweeps but hide path-dependence such as stops, margin calls, partial fills and liquidation. Event-driven engines (e.g. NautilusTrader, backtrader, Lean/QuantConnect, hftbacktest) are slower but can share code with live trading. Use vectorized for research screening and event-driven for final validation, with the *same* strategy code used live.
- **Paper or shadow trading before going live:** no authoritative standard was found. A common practice is at least 1–3 months, or about 100 or more trades, of paper or shadow trading. Then go live at small size, for example 10% of target risk, and scale up only if live slippage and fill rates fall within the backtest assumptions.

### Gaps
- Walk-forward analysis, purged cross-validation (*Advances in Financial Machine Learning*, 2018) and specific backtester documentation were not fetched. Tool names come from prior knowledge.
- No authoritative source found for minimum paper-trading duration.

---

## 3. Italy/EU regulation: MiCA/CASP, ESMA CFD rules, CONSOB, PRIIPs/KID, licensing for personal automated trading, DAC8

### Takeaway
The Italian MiCA transitional regime **ended June 30, 2026**. Since July 1, 2026, only MiCA-authorised CASPs (domestic, or passported from another EU state) may serve Italian clients. An individual trading their own money does not need a licence. The constraints that bite a retail trader are ESMA's CFD leverage caps, PRIIPs blocking US-domiciled ETFs, and venue choice, since unauthorised foreign exchanges may cut off Italian users. DAC8 crypto data collection started **Jan 1, 2026**, with the first report due **June 30, 2027**.

### Cited Findings
**MiCA in Italy (changed rule, dates)**
- The Italian national transitional period for MiCA **ended June 30, 2026**. From **July 1, 2026**, the market is reserved to authorised CASPs. A joint Consob–Banca d'Italia communiqué dated June 30, 2026 published the list of authorised entities. — [Consob news page (title: "Termina il periodo transitorio... 9 soggetti abilitati")](https://www.consob.it/web/consob/w/termina-il-periodo-transitorio-del-regolamento-mica-sulle-cripto-attivit%C3%A0-in-italia-9-soggetti-abilitati); [Consob joint communiqué 30 June 2026](https://www.consob.it/web/area-pubblica/w/comunicato-stampa-congiunto-consob-banca-d-italia-del-30-giugno-2026); [Borsa Italiana/Teleborsa](https://www.borsaitaliana.it/borsa/notizie/teleborsa/finanza/termina-il-periodo-transitorio-del-micar-sulle-cripto-in-italia-9-soggetti-abilitati-255_2026-06-30_TLB.html?lang=it)
- The transitional regime applied only to entities already on the **OAM VASP register as of Dec 27, 2024**, which had to file a CASP application by **Dec 30, 2025** to keep operating until June 30, 2026. — [PagamentiDigitali](https://www.pagamentidigitali.it/esperti-e-analisti/micar-finisce-il-periodo-transitorio-dal-1-luglio-il-mercato-crypto-europeo-entra-nel-regime-delle-autorizzazioni/); [Cointelegraph](https://cointelegraph.com/news/italy-consob-mica-deadlines-crypto-vasps)
- Reported names of authorised CASPs include CheckSig, Conio, CryptoSmart, Hercle, Hodlie, Olliv Italia and Riv Digital. The count varies by source: 8 CASPs, or "9 abilitati" counting one notified intermediary. Consob issued its first CASP authorisation on May 7, 2026. — [PagamentiDigitali](https://www.pagamentidigitali.it/esperti-e-analisti/micar-finisce-il-periodo-transitorio-dal-1-luglio-il-mercato-crypto-europeo-entra-nel-regime-delle-autorizzazioni/); [Consob communiqué 7 May 2026](https://www.consob.it/documents/d/area-pubblica/comunicato-stampa-del-7-maggio-2026)
- In December 2025 Consob warned investors to check the OAM register or the ESMA register to confirm that a provider is entitled to operate in Italy. — [Consob press release 4 Dec 2025](https://www.consob.it/web/consob-and-its-activities/w/press-release-of-4-december-2025)
- ESMA also clarified operator obligations and warned investors around the July 1 end of the transitional period. — [Consob/ESMA notice](https://www.consob.it/en/web/consob/w/cripto-attivit%C3%A0-dal-primo-luglio-scade-il-periodo-transitorio-mica-l-esma-chiarisce-gli-obblighi-per-gli-operatori-e-avvisa-gli-investitori-1)
- The Banca d'Italia CASP FAQ is a reference for the authorisation regime. — [Banca d'Italia FAQ CASP](https://www.bancaditalia.it/compiti/vigilanza/accesso-mercato/soggetti-mercato-cripto-attivita/casp/faq-casp/)

**ESMA CFD and leverage restrictions** (see §1 for the tiers)
- Leverage caps run from 30:1 to 2:1 (2:1 for crypto CFDs), with margin close-out at 50% and negative balance protection, for retail clients from Aug 1, 2018. These were first renewed every three months as temporary ESMA measures. — [ESMA](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options); [ESMA renewal May 2019](https://www.esma.europa.eu/node/87118)
- National authorities can depart from ESMA's tiers. For example, the UK FCA set 30:1 for certain government-bond CFDs. — [ESMA opinion on UK measures](https://www.esma.europa.eu/sites/default/files/library/esma-35-43-1961-esma_opinion_under_article_432_mifir_uk_cfd.pdf)

**PRIIPs/KID**
- Since 2018, EU retail investors generally cannot buy **US-domiciled ETFs**, because PRIIPs requires a KID and US issuers do not produce one. — [European Parliament question E-004745/2021](https://www.europarl.europa.eu/doceo/document/E-9-2021-004745_EN.html); [justETF](https://www.justetf.com/ch-en/news/etf/us-domiciled-etfs.html)
- Interactive Brokers restricts PRIIPs without a KID for EEA retail clients and offers CFDs on large US ETFs as a workaround, because EU-issued CFDs come with KIDs. Options, futures, CFDs, ETFs and ETNs are listed as typical PRIIPs. — [IBKR PRIIPs overview](https://www.interactivebrokers.com/support/faq/content/1117389637); [IBKR KB](https://ibkb.interactivebrokers.com/node/2993)

**DAC8 (new rule from Jan 1, 2026)**
- Italy transposed DAC8 by **Legislative Decree 194/2025** (dated Dec 10, 2025; published in the Gazzetta Ufficiale Dec 22, 2025). Reporting Crypto-Asset Service Providers, meaning MiCA CASPs plus non-CASP "Crypto-Asset Operators", must collect user and transaction data **from Jan 1, 2026**. The **first report to the Agenzia delle Entrate is due June 30, 2027** for 2026, and the **first cross-border exchange is due Sept 30, 2027**. An Agenzia delle Entrate implementing provision was signed on June 22, 2026. Some sources misprint the decree as 194/2024. — [KPMG TaxNewsFlash, Jul 2026](https://kpmg.com/us/en/taxnewsflash/news/2026/07/tnf-italy-implementing-measures-for-dac8-under-carf.html); [International Tax Review](https://www.internationaltaxreview.com/article/2fq0qx64gh6b9vr6bm70g/sponsored/eu-administrative-cooperation-in-taxation-italys-implementation-of-dac8-at-a-glance); [RegFollower](https://regfollower.com/italy-finalises-implementation-of-dac8-crypto-asset-reporting-framework/)

### Inferences
- **Licensing for personal automated trading:** no licence is needed. MiFID II Art. 2(1)(d) exempts persons dealing on own account unless they are market makers, members or participants of a venue with direct electronic access, use a *high-frequency algorithmic trading technique*, or execute client orders. MiCA regulates service providers, not individuals trading their own assets. **[prior knowledge, not re-verified — MiFID II text at EUR-Lex, Directive 2014/65/EU]**
  - The desk does need a licence or authorisation if it manages money for others, offers signals or copy-trading for a fee, or runs a pooled vehicle. That would be portfolio management, investment advice or collective investment.
- **Compliance rule:** maintain a venue allowlist checked against the ESMA interim MiCA register and the Consob/Banca d'Italia list. Expect unauthorised offshore exchanges to geo-block Italian residents after July 1, 2026, and build in graceful wind-down, since positions or withdrawals could be frozen.
- **DEXs:** MiCA Recital 22 places services provided in a *fully decentralised* manner outside scope. **[prior knowledge, not re-verified]** Using DEXs is therefore not directly regulated for the user, but brings no investor protection, and front-ends may still geo-block. All tax obligations still apply, and the user must self-report because no DAC8 reporter exists for self-custody.
- **PRIIPs workarounds:** use UCITS (EU-domiciled) ETF equivalents, listed options or futures where the exchange or OCC provides a KID, or elective professional client status. Professional status requires meeting MiFID II criteria (portfolio size, trade frequency, experience) and waives retail protections, including ESMA's leverage caps and negative balance protection.
- **Market abuse:** EU MAR applies to individuals and to crypto under MiCA's market-abuse title. Automated strategies must avoid spoofing or layering patterns, such as high cancel ratios that look like manipulation, wash trading, and pump-coordinated memecoin entries. **[prior knowledge, not re-verified]**

### Gaps
- consob.it could not be fetched in this session. The exact list and count of Italian CASPs (8 or 9), and whether Consob adopted its own permanent national CFD measure, are unverified.
- Not verified whether US listed equity and index options are currently tradable by Italian retail clients at major brokers. A KID provided by OCC or the exchange is believed to make this possible, but this is unconfirmed.
- MiFID II, MiCA and MAR texts were not fetched. See EUR-Lex.

---

## 4. Italy tax: crypto rate, RW/IVAFE/IVCA, dichiarativo vs amministrato, forex/CFD/options, loss carryforward

### Takeaway
**Confirmed: crypto capital gains realised from Jan 1, 2026 are taxed at 33%.** The rise was legislated in the 2025 budget law and made operative by the 2026 budget law, L. 199/2025. Euro-denominated MiCA-compliant EMTs stay at 26%, and the €2,000 exemption is abolished from 2025. Forex, CFD, options and futures gains of individuals remain "redditi diversi" at 26%. Foreign broker accounts work under the regime dichiarativo: the trader self-reports in quadro RT and RW (or W for crypto) and pays IVAFE or IVCA at 0.2%. Capital losses carry forward four years but offset only redditi diversi.

### Cited Findings
**Crypto rate (changed rule)**
- Crypto-asset gains realised **from 2026 are taxed at 33%**, regardless of purchase date. The increase was already in the 2025 budget law and was made operative by the 2026 budget law (**L. 199/2025**). **Euro-denominated EMTs compliant with MiCA stay at 26%**. Other stablecoins, such as USD stablecoins, are taxed at 33%. — [Fiscal Focus](https://www.fiscal-focus.it/quotidiano/il-quotidiano/articoli-fisco/cripto-attivita-2026-aliquota-al-33-ma-scatta-una-deroga-per-i-token-di-moneta-elettronica-in-euro,3,180507); [NT+ Fisco / Il Sole 24 Ore](https://ntplusfisco.ilsole24ore.com/art/criptoattivita-2026-aliquota-agevolata-gli-emt-e-nuovi-obblighi-isee-AI00hqp); [ItaliaOggi](https://www.italiaoggi.it/diritto-e-fisco/fisco/manovra-2026-plusvalenze-cripto-tassate-al-33-gi0qmko8); [IPSOA editorial Feb 2026 on legitimacy of 33%](https://www.ipsoa.it/documents/quotidiano/2026/02/14/legittima-tassazione-33-criptovalute)
- The **€2,000 exemption threshold on crypto gains was removed from 2025**. Crypto assets now count toward ISEE wealth, with technical rules left to an implementing decree. — [Agenda Digitale](https://agendadigitale.eu/cultura-digitale/tassazione-criptovalute-cosa-cambia-con-la-legge-di-bilancio-2026); [NT+ Fisco](https://ntplusfisco.ilsole24ore.com/art/criptoattivita-2026-aliquota-agevolata-gli-emt-e-nuovi-obblighi-isee-AI00hqp)
- *Conflict:* one secondary guide claims 26% continues for 2026 income. The majority of sources, including Il Sole 24 Ore, ItaliaOggi and Fiscal Focus, say 33%, with 26% only for euro EMTs. The 26% claim most likely confuses the general rate with the EMT exception. — [Sky TG24 730/2026 guide](https://tg24.sky.it/economia/2026/05/26/criptovalute-730-2026-dichiarazione-redditi-regole)

**Crypto reporting and wealth tax**
- Crypto holdings are reported in **quadro W**, which replaced RW for crypto. **IVCA = 0.2% (2 per mille)** of the year-end value, payable even if nothing was sold. Gains go in **quadro T (730)** or **quadro RT (Redditi PF)**. **Losses carry forward to the four following tax years** if they are declared. — [Agenda Digitale](https://www.agendadigitale.eu/documenti/come-gestire-le-criptovalute-nella-dichiarazione-dei-redditi-le-regole-2025-e-2026/); [Divly](https://divly.com/it/guides/tasse-crypto-dichiarazione-fiscale-quadro-rw-2026); [Centro Fiscale](https://centrofiscale.com/criptovalute-modello-730-2026-regole-dichiarazione/)

**Forex/CFD/options/futures**
- For private individuals, gains from Forex, CFDs and derivatives are **redditi diversi di natura finanziaria**, art. 67(1)(c-quater) TUIR, taxed at **26%** imposta sostitutiva. Binary options are also redditi diversi (Ris. 71/E/2016). — [Fiscomania – Forex](https://fiscomania.com/tasse-sul-forex-report/); [Fiscomania – binary options](https://fiscomania.com/opzioni-binarie-il-regime-di-tassazione); [Fiscoinvestimenti 2026 guide](https://fiscoinvestimenti.it/tassazione-opzioni-derivati-2026/)
- The Agenzia delle Entrate Risoluzione 67/E of July 6, 2010 is the key ruling on leveraged forex. — [AdE Ris. 67/E 2010 (PDF)](https://www.agenziaentrate.gov.it/portale/documents/20143/305286/Ris+67+del+06+07+2010_ris67Edel6luglio2010.pdf/a4a1d526-5e67-a797-09a9-411cf87e76a6)
- **Foreign broker means regime dichiarativo.** With no Italian withholding agent, the trader reports the net result in **quadro RT** of the Redditi PF return, based on the broker's reports. A "tax account" shown by a foreign CFD broker does not remove the filing obligation. — [Fiscoinvestimenti](https://fiscoinvestimenti.it/tassazione-opzioni-derivati-2026/); [InvestireOggi](https://www.investireoggi.it/trading-online-tassazione-nel-caso-di-broker-estero/)
- **Derivative losses offset only other redditi diversi.** They cannot offset redditi di capitale such as coupons, dividends or fund distributions. — [Fiscoinvestimenti](https://fiscoinvestimenti.it/tassazione-opzioni-derivati-2026/); [Fiscomania – minusvalenze forex](https://fiscomania.com/minusvalenze-forex-trading-tassazione/)

### Inferences
Items marked **[prior knowledge, not re-verified]** should be confirmed with a commercialista.
- **Crypto legal basis:** crypto gains fall under art. 67(1)(c-sexies) TUIR, introduced by L. 197/2022. The rate went from 26% to 33% via L. 207/2024 (2025 budget law), effective for gains from Jan 1, 2026. **[prior knowledge, not re-verified; consistent with sources saying the increase "derives from the 2025 manovra"]**
- **Crypto-to-crypto swaps** between assets with the same "characteristics and functions" are not taxable events. Crypto→fiat and crypto→goods/services are taxable. Treatment of crypto→stablecoin is debated. **[prior knowledge, not re-verified]** The bot's tax ledger must classify each swap type.
- **IVAFE on foreign broker accounts:** 0.2% of the value of financial products held abroad, plus a flat €34.20 on foreign current or deposit accounts with average balance above €5,000. Foreign accounts go in quadro RW. **[prior knowledge, not re-verified]** The bot must keep year-end valuations and daily balances per account.
- **Forex currency-holding rule:** gains on foreign-currency deposits are taxable if the balance exceeded €51,645.69 for 7 consecutive business days in the tax year, art. 67(1)(c-ter) and (1-ter) TUIR. **[prior knowledge, not re-verified]** This matters for multi-currency broker cash balances, including USD margin cash at IBKR.
- **Redditi di capitale vs redditi diversi asymmetry:** gains from ETF/OICR sales and distributions are mostly redditi di capitale (with some exceptions), so trading losses cannot offset them. Prefer harmonised instruments or account for losses becoming unusable. **[partially sourced above]**
- **Business-income requalification risk:** very high-frequency, organised trading could in theory be challenged as business income (reddito d'impresa) with IRPEF progressive rates. No guidance was found. Flag for an advisor.
- **Hard-coded tax rules for the bot:**
  1. Per-lot, per-category ledger tagged as c-quater (derivatives/forex/CFD), c-sexies (crypto), c-ter (currency), or redditi di capitale.
  2. Apply 33% to crypto (26% for euro EMTs) and 26% elsewhere.
  3. Expire losses after 4 tax years.
  4. Year-end snapshots for RW, W, IVAFE and IVCA.
  5. Export in quadro RT/RW/W format.
  6. Reconcile against DAC8 data the exchange will have reported (from 2026 onward).

### Gaps
- Could not fetch the Agenzia delle Entrate or Gazzetta Ufficiale texts of L. 199/2025 or L. 207/2024 directly. Rates are confirmed only by multiple secondary press sources.
- Not confirmed whether crypto (c-sexies) losses can offset derivative or other redditi diversi gains, or only crypto gains.
- Which foreign brokers offer the Italian regime amministrato (with an Italian fiscal representative) was not researched.
- No 2026 change to forex, CFD or options rates was found. The planned broader reform of redditi finanziari (delega fiscale) was not checked.

---

## 5. US comparison: PDT rule, wash-sale, Section 1256, 1099-DA

### Takeaway
**Changed rule: the US Pattern Day Trader regime has been abolished.** On April 14, 2026 the SEC approved FINRA Rule 4210 amendments that replace the PDT designation and the $25,000 minimum with intraday margin standards, effective June 4, 2026, with a transition period. Crypto broker reporting on Form 1099-DA started with gross proceeds for 2025 and adds cost basis for covered assets acquired from Jan 1, 2026.

### Cited Findings
- FINRA adopted "new intraday margin standards to replace in their entirety" the day-trading margin requirements of Rule 4210. **The PDT designation and $25,000 minimum equity are eliminated, and day trades are no longer counted.** — [FINRA Regulatory Notice 26-10](https://www.finra.org/rules-guidance/notices/26-10); [Federal Register 2026-07485](https://www.federalregister.gov/documents/2026/04/17/2026-07485/self-regulatory-organizations-financial-industry-regulatory-authority-inc-notice-of-filing-of)
- The SEC approved this around **April 14, 2026**. A law-firm memo says April 15. — [Schwab](https://www.schwab.com/learn/story/sec-approves-scrapping-25000-day-trader-minimum); [WilmerHale](https://www.wilmerhale.com/en/sitecore/content/whlaunch/home/research/news-publications/20260423-sec-approves-amendments-to-finra-rule-4210-replacing-day-trading-margin-requirements-with-a-modernized-intraday-margin-standard)
- **Effective June 4, 2026**, with a transition period. Minimum equity is now the standard $2,000 margin-account minimum. — [Investor.gov](https://www.investor.gov/introduction-investing/investing-basics/glossary/pattern-day-trader); [E*TRADE](https://us.etrade.com/knowledge/library/margin/pattern-day-trading-rule-change)
- **Form 1099-DA:**
  - For 2025 transactions, brokers reported gross proceeds and reporting basis was optional.
  - For sales from Jan 1, 2026, brokers must report basis for *covered* digital assets, meaning those acquired on or after Jan 1, 2026 and held continuously at the same broker. Noncovered assets get gross proceeds only.
  - Regulated futures and §1256 options on digital assets are reported on 1099-B, not 1099-DA.
  - — [IRS Instructions for Form 1099-DA](https://www.irs.gov/instructions/i1099da); [Awaken Tax](https://awaken.tax/media/article/form-1099-da); [Fidelity](https://www.fidelity.com/learning-center/trading-investing/crypto/1099-da)
- **Wash-sale:** Coinbase states that the §1091 wash-sale rule does not currently apply to crypto because it covers stock and securities. This is a broker statement, not an IRS ruling. — [Coinbase Help](https://help.coinbase.com/en/coinbase/taxes/forms-reports/1099da)

### Inferences
- **Section 1256 [prior knowledge, not re-verified]:** regulated futures, non-equity listed options (for example SPX index options), dealer equity options and certain foreign currency contracts are marked to market at year end and taxed **60% long-term / 40% short-term** regardless of holding period. Losses can be carried back 3 years against 1256 gains. Wash-sale rules do not apply to 1256 contracts. Spot forex defaults to §988 ordinary treatment unless the trader elects out where eligible.
- **Wash sale for stocks and options [prior knowledge]:** a loss is disallowed if substantially identical securities are bought within 30 days before or after the sale. An automated system re-entering the same ticker routinely triggers this, so the US module needs a wash-sale tracker. Legislative proposals to extend wash-sale rules to crypto have circulated. No enacted change was found in this session.
- **Italy vs US for this desk:**
  - Italy has no wash-sale rule (gains and losses are realised per transaction under LIFO/average-cost conventions — verify), no 60/40 treatment, and a flat 26% (33% crypto) rate. Losses last 4 years but are trapped by category.
  - The US offers §1256 benefits and unlimited capital-loss carryforward (with the $3,000 per year limit against ordinary income).
  - With PDT gone, small US accounts can day-trade freely.

### Gaps
- The IRS text on §1256 and §1091 was not fetched.
- The status of any 2026 US crypto wash-sale legislation was not verified.
- Details of FINRA's new intraday margin calculation, for example how intraday margin deficits are computed and called, were not extracted from Notice 26-10.
