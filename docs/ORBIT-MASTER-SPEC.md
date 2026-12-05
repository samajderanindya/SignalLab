# ORBIT — Master Product & Technical Specification
**Document:** ORBIT-MASTER-SPEC  
**Version:** 0.1.0 (M0 baseline)  
**Status:** Architecture baseline; implementation gates defined  
**Date:** 2026-12-06

## 1. Product definition

ORBIT is a commercial, multi-tenant, global multi-asset market intelligence, quantitative research, strategy validation and portfolio execution platform. It will initially operate in research and paper-trading mode. Live execution is a later, separately approved capability.

**M0 decisions**
- Scope: global research across asset classes and markets.
- Data acquisition: free-first. Free sources are used only within their permitted terms; free does not mean redistributable or commercially licensed.
- Hosting: cloud-first, designed for resilient 24/7 operation.
- Execution: paper trading first; broker-connected live execution is disabled until all applicable legal, broker, exchange, security and operational gates pass.
- Commercial model: subscriptions for research/intelligence, strategy analytics/signals, customer-controlled broker execution where permitted, and enterprise capabilities.
- Initial product design: global research, jurisdiction-aware availability; customer onboarding and execution jurisdiction are determined per user and product rather than assuming worldwide regulatory permission.

## 2. Product outcomes

1. Consolidate multi-asset market, macroeconomic, company, instrument, event and alternative data with provenance and point-in-time timestamps.
2. Turn raw data into explainable market intelligence and structured research.
3. Generate strategy hypotheses and reproducible tests across asset classes and time horizons.
4. Evaluate strategies using realistic costs, execution assumptions, walk-forward and out-of-sample validation.
5. Support portfolios, risk analytics, paper orders and reconciled simulated positions.
6. Offer subscription-controlled features to multiple customers with strong tenant isolation.
7. Add broker integrations only through approved, jurisdiction-aware adapters with customer authorization and independent risk controls.

## 3. Non-goals and hard boundaries

- No promise of returns, guaranteed profits, or claims that an AI model can reliably predict markets.
- No autonomous live trading in M0–M7.
- No experimental model may modify production strategy code, risk limits, permissions, secrets or broker configuration.
- No direct access by language models to broker credentials or unrestricted order placement.
- No redistribution of market data, derived datasets or signals unless the relevant provider's license and applicable law permit it.
- No dependence on mobile-device uptime for market ingestion, scheduling or execution.
- No use of accessibility scraping, screen scraping or camera/OCR capture as the production market-data backbone when official or licensed feeds are available.
- No cross-tenant access to customer portfolios, data, strategies, keys or audit records.

## 4. Asset and research coverage

The canonical instrument model must accommodate:
- Equities and ETFs
- Indices
- Futures and forwards
- Listed options and other exchange-traded derivatives
- FX spot and currency derivatives
- Bonds and rates
- Commodities
- Digital assets, only where legal, data access and product policy permit
- Funds and other instruments added through explicit adapters

The system must not pretend all asset classes share identical market hours, calendars, contract specifications, corporate actions, tick sizes, settlement, margin, expiry, liquidity or pricing conventions. Those belong in asset-class and venue-specific metadata.

Research horizons:
- Intraday
- Swing
- Position/delivery
- Long-term investment
- Event-driven and macro horizons

## 5. User-facing product modules

### 5.1 Market workspace
Global watchlists, instrument search, cross-asset dashboards, market sessions, alerts, news/events, volatility and liquidity context. Every displayed data point carries source, timestamp, delay/quality and licensing classification where relevant.

### 5.2 Intelligence and research
Structured summaries, event impact maps, company/sector/macro research, historical analogues, scenario analysis and explainable thesis tracking. Distinguish observed facts, source claims, model inferences and uncertainty.

### 5.3 Quant research lab
Strategy builder, indicator library, hypothesis registry, parameter/version control, notebooks or reproducible jobs, experiment tracking, backtests and comparison reports. Every experiment records data snapshot, code/version, parameters, costs, assumptions and output metrics.

### 5.4 Strategy and signal catalogue
Each strategy definition includes asset class, eligible instruments, timeframe, regime assumptions, entry/exit logic, sizing, exposure constraints, costs, slippage model, validation evidence, known failure modes, version, owner/approval and status. Status lifecycle: draft → research → validation → paper-approved → production-approved (future) → suspended/retired.

### 5.5 Portfolio and risk
Positions, cash, exposure, concentration, factor/sector/currency risk, correlation, drawdown, liquidity, scenario/stress tests and risk explanations. Portfolio-level and account-level limits are independently enforced.

### 5.6 Paper execution
Simulated orders, realistic fill models, fees, spreads, slippage, partial fills, rejected orders, market sessions, order lifecycle, position/cash ledger and reconciliation. Paper mode must clearly label simulated data and fills.

### 5.7 Broker gateway (future gated module)
Provider-specific adapters, OAuth/API authorization where supported, account discovery, order validation, idempotency, order state machine, broker reconciliation, rate limits, retries, kill switch and immutable audit. No live adapter is enabled by default.

### 5.8 Commercial administration
Tenant and user management, role-based access, subscription entitlements, quotas, billing integration, usage metering, support/audit workflows, data-license controls, jurisdiction policy and service notices.

## 6. System architecture

Start as a **modular monolith with independently deployable workers**, not a fleet of microservices. Split services only when scale, reliability or team ownership justifies it.

### 6.1 Application layer
- Mobile-first responsive PWA.
- React + TypeScript + Vite.
- Server-side authenticated API; no secrets in the browser.
- Accessible, low-bandwidth interface; Android Chrome/PWA is a primary test surface.

### 6.2 Backend
- Python + FastAPI for typed APIs and orchestration.
- Pydantic contracts and explicit API versioning.
- Separate worker processes for ingestion, scheduled research, backtests and notifications.
- Async job model for long-running work; user interface receives job state and results.

### 6.3 Data and analytics
- PostgreSQL: tenants, identities, instruments, metadata, orders, portfolios, strategy versions, entitlements, audit references and transactional records.
- Parquet/object storage: immutable raw and normalized historical datasets, experiment artefacts and reports.
- Redis: cache, rate limits and ephemeral coordination only; not the system of record.
- Columnar/time-series analytics store is a later scale decision, not an M0 dependency.
- Event streaming is introduced only when throughput/latency requires it; begin with durable queues/jobs and transactional outbox patterns.

### 6.4 Quantitative stack
- NumPy, Pandas and/or Polars for research data processing.
- SciPy and scikit-learn for statistical methods.
- LightGBM/PyTorch only when a validated use case justifies their operational cost.
- A common strategy interface, instrument metadata model, calendar model, cost model and portfolio simulator.
- Deterministic, reproducible experiment execution with pinned dependencies and versioned inputs.

### 6.5 Cloud and operations
Cloud deployment with separate development, staging and production environments; infrastructure-as-code; containerized services; managed PostgreSQL where economically viable; encrypted object storage; secrets manager; backups and tested restore; central logs, metrics, traces and alerting. Initial cloud provider selection must be based on free-tier reality, region/data residency, security and exit portability—not brand preference.

### 6.6 Logical data flow
Licensed/public sources → ingestion adapters → raw immutable landing zone → validation/normalization → canonical market-data store → feature/event store → research and strategy experiments → independent validation gates → paper portfolio/execution → customer application and reports.

## 7. Canonical data model

Core entities:
- Tenant, User, Role, Permission, Subscription, Entitlement
- DataProvider, DataLicense, DataSource, IngestionRun, DatasetVersion
- Venue, MarketCalendar, AssetClass, Instrument, ContractSpecification
- Quote, Trade, Bar, CorporateAction, FundamentalObservation, MacroObservation
- NewsItem, Event, EventImpact, SourceCitation
- FeatureDefinition, FeatureValue, Strategy, StrategyVersion, Experiment, BacktestRun
- Portfolio, Account, Position, CashMovement, RiskLimit, RiskSnapshot
- Order, OrderEvent, Fill, BrokerConnection, ReconciliationRun
- AuditEvent, Alert, Notification, UsageRecord

All time-series records must distinguish event time, source publication time, ingestion time and system availability time. Store timezone-aware timestamps in UTC and retain source timezone/session metadata. Never overwrite raw source records; corrections create new versions with lineage.

## 8. Data acquisition and licensing policy

Free-first means:
1. Prefer official exchange/regulator/central-bank/government sources and documented public APIs.
2. Use provider adapters with explicit rate limits, attribution, caching and terms metadata.
3. Classify each source as internal research only, personal/non-commercial, commercial display, redistribution permitted, or unknown/blocked.
4. Block customer-facing redistribution when rights are unknown or inadequate.
5. Do not scrape websites in violation of terms or technical controls.
6. Maintain a data-provider register with terms URL, license scope, permitted use, attribution, delay, coverage, rate limits, retention and review date.
7. Use synthetic fixtures for engineering when live data licensing is unresolved.
8. Make the platform multi-provider from the start; no single free API should become a critical dependency.

## 9. Backtesting and validation standard

Backtests must address:
- Point-in-time data and survivorship bias, including delisted instruments.
- Look-ahead leakage, leakage through feature construction and label overlap.
- Corporate actions, dividends, splits, symbol changes and contract rolls.
- Exchange calendars, holidays, sessions, auctions and timezone shifts.
- Bid/ask spread, commissions, exchange fees, taxes, funding, borrow, slippage and market impact.
- Liquidity, participation and capacity constraints.
- Futures expiry/roll and options expiry, exercise/assignment, volatility surface and Greeks where applicable.
- FX conversion and multi-currency cash/exposure.
- Partial fills, rejects, latency and order sizing assumptions.
- Train/validation/test separation, walk-forward testing, out-of-sample and regime-specific performance.
- Parameter sensitivity, multiple-testing/data-snooping risk and strategy degradation.

Metrics include CAGR/return, volatility, Sharpe, Sortino, max drawdown, recovery, expectancy, profit factor, tail loss/expected shortfall, turnover, hit rate, exposure, capacity and execution shortfall. Metrics must be accompanied by assumptions and sample size. Optimise robust, capacity-aware, risk-adjusted behaviour—not the best historical equity curve. The system may recommend no trade when evidence is weak.

## 10. Adaptive learning and AI governance

Learning lifecycle: observe → formulate hypothesis → design experiment → challenge assumptions → validate out of sample → paper deploy → monitor → approve/suspend/retire.

- Separate research models from production inference.
- Champion/challenger comparison; no self-promotion to production.
- Model cards, dataset lineage, evaluation windows, drift and calibration monitoring.
- Versioned prompts, model identifiers, parameters and outputs for AI-assisted research.
- LLMs may explain and organise evidence but cannot fabricate missing market facts; all factual claims require source provenance.
- AI-generated strategy changes require deterministic tests, backtest review, independent risk approval and human release authorization.
- Fail closed for new orders if market data is stale, risk service unavailable, account state uncertain or broker connection unhealthy.

## 11. Risk and execution safety

Independent risk service/engine with hard limits:
- Maximum order notional and quantity
- Per-instrument, sector, asset-class and portfolio exposure
- Leverage/margin and concentration
- Daily loss and drawdown thresholds
- Volatility/liquidity filters
- Price collars and stale-price rejection
- Duplicate-order and idempotency protection
- Market-session and instrument-status validation
- Broker/account permission checks
- Kill switch and order cancellation controls
- Reconciliation of broker state against internal ledger
- Partial-fill, reject, timeout and disconnect handling

Risk limits are configuration-controlled, audited and cannot be changed by an AI agent. If critical safety dependencies fail, reject new orders and alert. Existing position handling requires a separately tested emergency policy; never assume that disconnecting automatically makes positions safe.

## 12. Security, privacy and tenancy

- Tenant-scoped authorization enforced server-side on every data access.
- Strong role-based access and least privilege.
- Encryption in transit and at rest; secrets in managed secret storage.
- No broker/API secrets in source control, client code, logs or model prompts.
- MFA for privileged accounts; secure session lifecycle.
- Immutable audit trail for authentication, data access, strategy approvals, risk changes, order intents and broker events.
- Rate limiting, abuse detection, input validation, dependency scanning and security testing.
- Backups, restore drills, incident response and breach notification procedures.
- Customer data export/deletion policies designed around legal retention requirements.
- Separate tenant keys/namespaces where warranted; automated cross-tenant isolation tests.

## 13. Compliance and jurisdiction policy

Global research coverage does not imply global permission to provide investment advice, signals, financial promotions, market-data redistribution or execution. Product availability must be controlled by a Jurisdiction Policy Engine using customer location/residency, product function, instrument, provider, broker, user classification and applicable approvals.

Before commercial launch in any jurisdiction, obtain qualified local legal/compliance advice on:
- Investment adviser/research analyst/portfolio manager or equivalent registration obligations.
- Whether signals, strategy recommendations, model portfolios or automated execution constitute regulated activity.
- Broker/exchange algo approval, provider empanelment, API controls, static IP, order tagging and recordkeeping.
- Marketing, performance presentation, conflicts, suitability, disclosures and complaint handling.
- Privacy, data residency, retention and cross-border transfers.
- Market-data licensing, display and redistribution rights.

For India, the platform must specifically assess SEBI requirements and exchange/broker implementation rules before any paid recommendations or retail algorithmic execution. For the US, EU/UK and other markets, assess the applicable adviser, broker, financial-promotion, investment-services and algorithmic-trading regimes. Disclaimers alone do not remove regulatory obligations.

## 14. Commercial model

Subscription-first:
- Explorer: basic market workspace and limited research.
- Intelligence: richer market/event/company research and alerts.
- Professional: quant lab, validated strategy analytics and paper portfolios.
- Enterprise: team controls, API, governance, custom data entitlements and support.

Tier names and pricing remain provisional. Entitlements must be enforced by backend policy, not hidden UI controls. No performance-based fee model is assumed in the initial release. Paid features must map to real operating cost and license rights.

## 15. Non-functional targets

Targets are engineering objectives, not current service guarantees:
- Availability: design for 24/7 ingestion and cloud recovery; establish SLOs after provider selection.
- Correctness: financial calculations use decimal/fixed-point where appropriate; deterministic tests for accounting and order state.
- Freshness: show measured feed delay; do not label a delayed source as real-time.
- Auditability: reproducible research and complete order/approval event history.
- Scalability: horizontally scalable workers; tenant-safe API; bounded resource use for backtests.
- Portability: containerized deployment, documented migrations and exportable datasets.
- Accessibility: responsive mobile-first UI with clear status, plain-language explanations and safe defaults.

## 16. Delivery roadmap and release gates

| Milestone | Scope | Exit gate |
|---|---|---|
| M0 | Product specification, architecture, repo audit, threat/risk register | Approved baseline and clean implementation target |
| M1 | Project skeleton, auth/tenant boundary, CI, config, migrations, health/observability | Tests, secure defaults, reproducible deploy |
| M2 | Instrument master, calendars, source registry, ingestion framework | Provenance, freshness and licensing metadata |
| M3 | Market data normalization and historical storage | Data quality checks and replayable datasets |
| M4 | Research workspace and event intelligence | Source-grounded outputs and audit trail |
| M5 | Strategy interface, experiment registry and backtest engine | Deterministic tests and validation controls |
| M6 | Portfolio simulator and independent risk engine | Risk invariants and fault-injection tests |
| M7 | Paper order lifecycle and reconciliation | Realistic fills, fees, failure handling |
| M8 | Customer PWA, subscriptions, entitlements and admin | Tenant isolation and product acceptance |
| M9 | Jurisdiction-specific compliance and broker adapter certification | Legal, broker, exchange and security approvals |
| M10 | Limited live pilot, monitoring and controlled rollout | Explicit go-live authorization and rollback readiness |

M1–M8 may overlap where dependencies allow, but live execution remains gated by M9/M10.

## 17. M0 acceptance criteria

- M0 decisions are recorded and versioned.
- Architecture is modular, testable and cloud-deployable.
- Research-global scope is separated from customer jurisdiction and live execution permission.
- Data licensing and provenance are first-class concepts.
- Paper trading is the only execution mode in the initial implementation.
- The SignalLab prototype is not adopted until source, dependency, license and security audit passes.
- A separate ORBIT codebase is preferred over replacing the existing SignalLab Android prototype.
- Every milestone has testable exit criteria and no AI-controlled bypass of risk/compliance gates.

## 18. Open implementation assumptions (resolved by default)

- Backend: FastAPI modular monolith + background workers.
- Frontend: React/TypeScript/Vite PWA.
- Primary system of record: PostgreSQL.
- Historical data: Parquet in object storage.
- Cache/coordination: Redis only as an accelerator.
- Initial analytics: Python/Polars/Pandas; avoid heavyweight streaming infrastructure until measured need.
- Initial deployment: cloud with portable containers; provider selection deferred until free-tier and region comparison is complete.
- First instrument coverage: a narrow vertical slice of liquid, well-documented instruments from multiple asset classes; architecture supports broader coverage.
