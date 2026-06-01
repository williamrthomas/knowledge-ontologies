# Knowledge Ontologies — Expansion Plan

## Current State (Phase 1 — Complete)

- **95 curated entries** across 17 categories
- 19 schools of thought represented
- 309 unique tags
- Editorial notes on every entry
- Structured JSON + CSV data with rich schema
- Live GitHub stats refresh script

### Category distribution (Phase 1)

| Category | Count |
|----------|-------|
| Domain Ontologies & Vocabularies | 21 |
| Foundational Standards & Specifications | 11 |
| Knowledge Graph Platforms | 10 |
| Foundational Papers & White Papers | 10 |
| Methodologies & Engineering | 8 |
| Upper & Foundational Ontologies | 6 |
| Tools — Editors & Authoring | 6 |
| Knowledge Graphs & Knowledge Bases | 5 |
| Communities & Venues | 4 |
| Tools — Reasoners | 3 |
| Tools — Pipelines & DevOps | 2 |
| Tools — Data Integration | 2 |
| Tools — KG + LLM | 2 |
| Learning Resources & Books | 2 |
| Tools — Documentation | 1 |
| Tools — Quality | 1 |
| Schools of Thought | 1 |

---

## Phase 2 — Expand to ~180 Entries

**Goal**: Double coverage by deepening underrepresented categories and adding new subcategories.

### New categories / subcategories

- **Ontology Alignment & Mapping** — LogMap, AML, AgreementMakerLight, OAEI campaigns
- **Ontology Repositories & Registries** — BioPortal, Linked Open Vocabularies (LOV), Ontology Lookup Service (OLS), AberOWL
- **Cultural Heritage & GLAM** — CIDOC CRM, EDM (Europeana Data Model), FRBR, BIBFRAME, RDA
- **Geospatial Ontologies** — GeoSPARQL, GeoNames, OWL-Time, OGC Sensor Things
- **Provenance & Workflows** — W3C PROV-DM/PROV-N, P-Plan, Common Workflow Language semantics
- **Privacy & Governance** — DPV (Data Privacy Vocabulary), ODRL, W3C PRMR
- **Materials & Engineering** — EMMO (Elementary Multiperspective Material Ontology), PIMS, NEXUS
- **Education** — ISCED, ESCO, IEEE LOM, OBO-style learning ontologies
- **Government & Civic** — DCAT-AP, ADMS, CPSV (Core Public Service Vocabulary)
- **More KG+LLM tools** — LangChain KG, Mem0, Cognee, FalkorDB, Memgraph
- **More foundational ontologies** — gist (Semantic Arts), Common Core Ontologies (CCO), YAMATO

### Deepen existing categories

- **Domain Ontologies**: Add more life sciences (HPO, MONDO, PRO, PATO, OBI), more finance (FRO, FRESCO), more web (ActivityStreams, ActivityPub vocab)
- **Knowledge Graph Platforms**: Add Oxigraph, FalkorDB, Memgraph, KuzuDB, Apache TinkerPop / Gremlin, JanusGraph, Dgraph, ArangoDB
- **Tools — Reasoners**: Add Konclude, JFact, Whelk
- **Tools — Mapping & Pipelines**: Add Karma, Mapeathon, SPARQL Generate, Apache Hop semantic mapping
- **Learning Resources**: Add the Stuckenschmidt / Harmelen "OWL Reasoning Cookbook," the Linked Data book by Heath & Bizer, online courses (Stanford CS520, FAIR Data MOOCs)
- **Communities & Venues**: SEMANTiCS conference, OWLED, ODBASE, K-CAP, NeSy workshop, ICBO

### Phase 2 quality criteria

- Minimum: actively maintained or canonically significant
- Editorial notes must explain *why it matters* relative to existing entries
- New entries should reference existing entries via `related_entries`

---

## Phase 3 — Relationship Graph

**Goal**: Build a structured graph of relationships between entries (currently `related_entries` is symmetric and untyped).

### Relationship types

- **builds_on** — A formally extends or depends on B (OWL builds_on RDF)
- **alternative_to** — A and B solve the same problem differently (SHACL alternative_to ShEx)
- **implements** — A is an implementation of B (Protégé implements OWL)
- **aligned_with** — A is methodologically aligned with B (Gene Ontology aligned_with BFO)
- **predecessor_of** — A is the historical predecessor of B (Frames predecessor_of OWL)
- **cited_in** — Paper A is foundational to artifact B

### Outputs

- `data/relationships.json` — typed edges between entry IDs
- Mermaid / D3 visualization of the catalog graph
- Auto-generated "See Also" sections in any per-entry markdown pages

---

## Phase 4 — Per-Entry Markdown Pages

**Goal**: One markdown file per entry under `entries/<category>/<id>.md`, generated from JSON with editorial expansion.

Each page includes:
- Extended editorial commentary (3-5 paragraphs)
- Key concepts with one-paragraph explanations
- Worked example or canonical use case
- Annotated bibliography / further reading
- Cross-references rendered as proper Markdown links
- Embedded relationship subgraph

Generator: `scripts/render_entries.py` produces pages from JSON + an optional `editorial/<id>.md` long-form supplement file (so editorial content lives alongside data without being duplicated).

---

## Phase 5 — Comparative Analyses

**Goal**: Long-form articles comparing entries on dimensions readers actually need.

Initial article ideas:

- **BFO vs DOLCE vs SUMO vs UFO** — the foundational ontology landscape
- **SHACL vs ShEx** — the validation languages
- **Property Graphs vs RDF** — when to use which
- **Materialization vs Virtualization** (RML/RMLMapper vs Ontop)
- **Methodologies compared** — METHONTOLOGY → NeOn → LOT progression
- **KG + LLM patterns** — GraphRAG, LlamaIndex KG, Cognee, Mem0 — what each is for
- **Healthcare interoperability stacks** — FHIR vs openEHR vs CDA
- **Open knowledge bases** — Wikidata vs DBpedia vs YAGO vs ConceptNet

Articles live under `essays/` and link back to catalog entries.

---

## Phase 6 — Companion Dataset and API

**Goal**: Make the catalog programmatically queryable.

- Publish `data/entries.json` and `data/relationships.json` as a Linked Data dataset (the catalog *is* a knowledge graph)
- Stand up a SPARQL endpoint over the catalog
- Provide a small REST/JSON API for clients that don't speak SPARQL
- Generate the catalog itself in SKOS for the categories/subcategories and OWL for the schema

---

## Maintenance Cadence

- **Monthly**: GitHub Actions refreshes live stats on the 1st of each month
- **Quarterly**: Editorial review of `status` and `current_version` fields
- **Annually**: Comprehensive review and addition of any major new releases (target +20 entries/year minimum)

---

## Out-of-Scope

To stay focused, the catalog deliberately does not cover:

- General-purpose graph algorithms / GNN libraries (TransE, PyG, DGL) — adjacent field
- Vector databases — covered elsewhere (Dataverse, ListVerse)
- General-purpose NoSQL document stores
- Decentralized identity (DIDs, Verifiable Credentials) beyond the touch points to ontologies
- LLM tooling that doesn't specifically use ontologies or KGs
