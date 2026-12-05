# ORBIT Architecture Decision Records — M0
## ADR-001: Separate ORBIT from SignalLab
**Decision:** Keep SignalLab intact and create ORBIT as a separate codebase.  
**Reason:** SignalLab currently appears to be an Android ZIP-based prototype with no visible cloud backend. Replacing it risks losing existing work and coupling a mobile prototype to a multi-tenant trading platform.  
**Status:** Accepted.

## ADR-002: Modular monolith before microservices
**Decision:** Use a modular FastAPI backend with independent worker processes and strict module boundaries.  
**Reason:** Early microservices add deployment, observability and security overhead before scale or team size justifies them.  
**Status:** Accepted.

## ADR-003: Research-global, jurisdiction-aware product
**Decision:** Research coverage may be global, but commercial product functions are gated per customer, asset, provider and jurisdiction.  
**Reason:** Research scope does not grant permission to provide regulated advice, redistribute data or execute orders in every country.  
**Status:** Accepted.

## ADR-004: Paper trading before live execution
**Decision:** Initial implementation has no live order route. Paper execution uses a separate simulator and explicit environment flag.  
**Reason:** Safety, validation, licensing and regulatory obligations must be proven before broker connectivity.  
**Status:** Accepted.

## ADR-005: Free-first data with licensing controls
**Decision:** Provider adapters carry machine-readable usage and license classifications; unknown rights block customer-facing display/redistribution.  
**Reason:** Publicly accessible or free APIs are not automatically licensed for commercial redistribution.  
**Status:** Accepted.

## ADR-006: PostgreSQL plus Parquet as the initial data foundation
**Decision:** PostgreSQL stores transactional and metadata records; Parquet/object storage stores immutable historical datasets and experiment artefacts.  
**Reason:** This keeps the first release simple and portable while supporting reproducible research.  
**Status:** Accepted.

## ADR-007: AI cannot change production permissions or risk controls
**Decision:** Models can propose research hypotheses and strategy revisions, but cannot approve themselves, change hard risk limits or access broker secrets.  
**Reason:** Experimental learning must not bypass independent governance.  
**Status:** Accepted.
