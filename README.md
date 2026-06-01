# Knowledge Ontologies

**A curated catalog of frameworks, standards, white papers, and open-source projects for building knowledge ontologies and knowledge graphs.**

![Entries](https://img.shields.io/badge/entries-95-blue)
![Categories](https://img.shields.io/badge/categories-17-green)
![Schools of Thought](https://img.shields.io/badge/schools-19-purple)
![License](https://img.shields.io/badge/license-CC%20BY%204.0-lightgrey)

---

## What is this?

Knowledge ontologies is a meta-repository that catalogs the most important building blocks for working with ontologies and knowledge graphs. Rather than maintaining yet another awesome list, it provides **structured, searchable data** about the canonical standards, foundational ontologies, domain vocabularies, knowledge graph platforms, tools, methodologies, white papers, schools of thought, and venues that shape the field — with editorial commentary, accurate metadata, and cross-references.

The focus is on the actual artifacts a practitioner reaches for: W3C standards, OWL/RDF reasoners, OBO Foundry ontologies, knowledge graph platforms, OBDA tools, ontology engineering methodologies, and the canonical papers that defined the field.

Data is available in both **JSON** and **CSV** formats for easy integration into tools, scripts, and dashboards.

---

## Stats

| Metric | Value |
|--------|-------|
| Total entries cataloged | 95 |
| Categories | 17 |
| Schools of thought | 19 |
| Tags | 309 |
| Data formats | JSON, CSV |
| Last updated | 2026-05-31 |

---

## Categories

### Foundational Standards & Specifications (11)

The W3C and ISO standards that define how knowledge is encoded, queried, validated, and exchanged.

| Entry | Year | Notes |
|-------|------|-------|
| [RDF 1.1](https://www.w3.org/TR/rdf11-concepts/) | 1999 | The graph data model under the Semantic Web |
| [OWL 2](https://www.w3.org/TR/owl2-overview/) | 2004 | Description-logic ontology language |
| [SKOS](https://www.w3.org/TR/skos-reference/) | 2009 | Thesauri and taxonomies |
| [SHACL](https://www.w3.org/TR/shacl/) | 2017 | Shapes-based validation for RDF |
| [ShEx](https://shex.io/) | 2014 | Shape Expressions (used at Wikidata) |
| [SPARQL 1.1](https://www.w3.org/TR/sparql11-query/) | 2008 | The SQL of the Semantic Web |
| [JSON-LD](https://www.w3.org/TR/json-ld11/) | 2014 | JSON serialization for Linked Data |
| [Turtle](https://www.w3.org/TR/turtle/) | 2008 | Human-readable RDF syntax |
| [R2RML / RML](https://www.w3.org/TR/r2rml/) | 2012 | Map relational and heterogeneous data to RDF |
| [LinkML](https://linkml.io/) | 2020 | Polyglot schema language (YAML → OWL/SHACL/JSON Schema) |
| [GQL (ISO/IEC 39075:2024)](https://www.gqlstandards.org/) | 2024 | First ISO property-graph query language |

### Upper & Foundational Ontologies (6)

The philosophical and structural foundations every domain ontology either uses or argues against.

| Entry | Year | School |
|-------|------|--------|
| [BFO](https://basic-formal-ontology.org/) | 2002 | Realism / OBO |
| [DOLCE](http://www.loa.istc.cnr.it/dolce/overview.html) | 2002 | Descriptive Ontology |
| [SUMO](https://www.ontologyportal.org/) | 2000 | Comprehensive KR |
| [Cyc](https://cyc.com/) | 1984 | Symbolic AI |
| [UFO](https://nemo.inf.ufes.br/en/projects/ufo/) | 2005 | Ontology-Driven Conceptual Modeling |
| [GFO](https://www.onto-med.de/ontologies/gfo) | 2006 | Multi-Categorial Ontology |

### Domain Ontologies & Vocabularies (21)

Production ontologies and controlled vocabularies for the web, healthcare, life sciences, finance, supply chain, and libraries.

| Entry | Domain |
|-------|--------|
| [Schema.org](https://schema.org/) | Web / SEO |
| [FOAF](http://xmlns.com/foaf/spec/) | Social |
| [Dublin Core](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/) | Metadata |
| [FHIR](https://hl7.org/fhir/) | Healthcare |
| [SNOMED CT](https://www.snomed.org/) | Clinical Terminology |
| [LOINC](https://loinc.org/) | Lab Observations |
| [ICD-11](https://icd.who.int/en) | Disease Classification |
| [RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/index.html) | Medications |
| [UMLS](https://www.nlm.nih.gov/research/umls/index.html) | Biomedical Metathesaurus |
| [MeSH](https://www.nlm.nih.gov/mesh/) | Biomedical Bibliographic |
| [openEHR](https://www.openehr.org/) | EHR Two-Level Modeling |
| [ISO 13606](https://www.iso.org/standard/67868.html) | EHR Communication |
| [Gene Ontology](https://geneontology.org/) | Life Sciences |
| [ChEBI](https://www.ebi.ac.uk/chebi/) | Chemistry |
| [Uberon](https://obophenotype.github.io/uberon/) | Anatomy |
| [FIBO](https://spec.edmcouncil.org/fibo/) | Finance |
| [XBRL](https://www.xbrl.org/) | Financial Reporting |
| [SCOR](https://www.ascm.org/learning-development/certifications-credentials/scor-ds/) | Supply Chain |
| [PROV-O](https://www.w3.org/TR/prov-o/) | Provenance |
| [DCAT](https://www.w3.org/TR/vocab-dcat-3/) | Data Catalogs |
| [WordNet](https://wordnet.princeton.edu/) | Lexical |

### Knowledge Graphs & Knowledge Bases (5)

Large public knowledge bases used as benchmarks, data sources, and architectural references.

| Entry | Notes |
|-------|-------|
| [Wikidata](https://www.wikidata.org/) | 100M+ items, CC0, Wikibase-powered |
| [DBpedia](https://www.dbpedia.org/) | Wikipedia-extracted Linked Data hub |
| [YAGO](https://yago-knowledge.org/) | Wikidata + Schema.org, SHACL-validated |
| [ConceptNet](https://conceptnet.io/) | Multilingual common-sense semantic network |
| [ATOMIC](https://allenai.org/data/atomic) | Inferential common-sense KG (COMET) |

### Knowledge Graph Platforms (10)

Triple stores, property graph DBs, and enterprise KG platforms.

| Entry | Type |
|-------|------|
| [Neo4j](https://neo4j.com/) | Labeled property graph DB |
| [Apache Jena](https://jena.apache.org/) | Java RDF framework + Fuseki |
| [RDF4J](https://rdf4j.org/) | Eclipse RDF framework |
| [GraphDB](https://www.ontotext.com/products/graphdb/) | OWL-reasoning triple store |
| [Stardog](https://www.stardog.com/) | Enterprise KG + virtualization |
| [Blazegraph](https://blazegraph.com/) | Powers Wikidata Query Service |
| [Amazon Neptune](https://aws.amazon.com/neptune/) | Managed RDF + property graph |
| [TerminusDB](https://terminusdb.com/) | Git-style versioned graph DB |
| [Wikibase](https://wikiba.se/) | The platform behind Wikidata |
| [metaphactory](https://metaphacts.com/) | Enterprise UI + Wikibase |

### Tools — Editors, Reasoners, Pipelines, Quality (13)

Authoring, reasoning, mapping, documentation, and QC tooling.

| Entry | Role |
|-------|------|
| [Protégé](https://protege.stanford.edu/) | The OWL/RDFS editor |
| [TopBraid Composer / EDG](https://www.topquadrant.com/products/topbraid-edg/) | Commercial SHACL/RDF editor |
| [ROBOT](https://robot.obolibrary.org/) | OBO ontology build tool |
| [Ontology Development Kit](https://github.com/INCATools/ontology-development-kit) | Project scaffolding |
| [HermiT](http://www.hermit-reasoner.com/) | OWL DL reasoner |
| [ELK](https://github.com/liveontologies/elk-reasoner) | OWL EL reasoner (SNOMED-scale) |
| [Pellet / Openllet](https://github.com/Galigator/openllet) | OWL DL + SWRL reasoner |
| [OWL API](http://owlcs.github.io/owlapi/) | Java OWL library |
| [RDFLib](https://rdflib.readthedocs.io/) | Python RDF library |
| [Owlready2](https://owlready2.readthedocs.io/) | Pythonic OWL programming |
| [pySHACL](https://github.com/RDFLib/pySHACL) | Python SHACL validator |
| [Ontop](https://ontop-vkg.org/) | OBDA / virtual KG |
| [RMLMapper / Morph-KGC](https://rml.io/) | RML mapping engines |
| [WIDOCO](https://github.com/dgarijo/Widoco) | Ontology documentation generator |
| [OOPS!](https://oops.linkeddata.es/) | Ontology pitfall scanner |

### Methodologies & Engineering (8)

How serious teams build ontologies — methodologies, patterns, and community standards.

| Entry | Era |
|-------|-----|
| [METHONTOLOGY](https://oa.upm.es/5484/) | 1997 |
| [Ontology 101 (Noy & McGuinness)](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf) | 2001 |
| [NeOn Methodology](http://neon-project.org/nw/Welcome_to_the_NeOn_Project.html) | 2008 |
| [Ontology Design Patterns](http://ontologydesignpatterns.org/) | 2007 |
| [OntoClean (Guarino & Welty)](https://www.cs.vu.nl/~guus/papers/Guarino02b.pdf) | 2002 |
| [LOT (Linked Open Terms)](https://lot.linkeddata.es/) | 2019 |
| [OBO Foundry](https://obofoundry.org/) | 2007 |
| [Industrial Ontologies Foundry](https://www.industrialontologies.org/) | 2017 |

### Foundational Papers & White Papers (10)

The canonical literature — read these to understand where the field came from.

| Paper | Year |
|-------|------|
| [Frames (Minsky)](https://web.media.mit.edu/~minsky/papers/Frames/frames.html) | 1974 |
| [KL-ONE](https://en.wikipedia.org/wiki/KL-ONE) | 1985 |
| [Gruber 1993 — Ontology Definition](https://tomgruber.org/writing/onto-design.pdf) | 1993 |
| [Guarino 1998 — Formal Ontology & Information Systems](http://www.loa.istc.cnr.it/old/Papers/FOIS98.pdf) | 1998 |
| [The Semantic Web (Berners-Lee, Hendler, Lassila)](https://www.scientificamerican.com/article/the-semantic-web/) | 2001 |
| [Semantic Web Layer Cake](https://www.w3.org/2007/03/layerCake.png) | 2000 |
| [Linked Data Design Principles (Berners-Lee)](https://www.w3.org/DesignIssues/LinkedData.html) | 2006 |
| [Google Knowledge Graph announcement](https://blog.google/products/search/introducing-knowledge-graph-things-not/) | 2012 |
| [Industry-Scale Knowledge Graphs (Noy et al.)](https://cacm.acm.org/research/industry-scale-knowledge-graphs/) | 2019 |
| [Knowledge Graphs Survey (Hogan et al.)](https://arxiv.org/abs/2003.02320) | 2021 |

### Schools of Thought (1)

Named research programs the entries trace back to.

| Entry | Notes |
|-------|-------|
| [Neuro-Symbolic AI](https://arxiv.org/abs/2305.00813) | The KG-meets-LLM intellectual home |

> Every entry also carries a `school_of_thought` field. Across the catalog there are **19 schools** represented, including Semantic Web, Description Logics, OBO/Realism, Linked Data, Labeled Property Graphs, Ontology-Driven Conceptual Modeling, Two-Level Modeling, Crowdsourced Knowledge Graphs, Pattern-Based Ontology Engineering, Neuro-Symbolic AI, and others.

### Tools — KG + LLM (2)

The new frontier — using ontologies and knowledge graphs to ground generative models.

| Entry | Notes |
|-------|-------|
| [GraphRAG (Microsoft)](https://microsoft.github.io/graphrag/) | LLM-extracted KGs + community summaries |
| [LlamaIndex KG](https://docs.llamaindex.ai/en/stable/examples/index_structs/knowledge_graph/KnowledgeGraphDemo/) | KG-from-documents for RAG |

### Learning Resources & Books (2)

| Entry | Audience |
|-------|----------|
| [Semantic Web for the Working Ontologist (Allemang, Hendler, Gandon)](https://www.morganclaypoolpublishers.com/catalog_Orig/product_info.php?products_id=1546) | Practitioner |
| [Foundations of Semantic Web Technologies (Hitzler, Krötzsch, Rudolph)](https://www.semantic-web-book.org/) | Academic |

### Communities & Venues (4)

| Venue | Type |
|-------|------|
| [Knowledge Graph Conference (KGC)](https://www.knowledgegraph.tech/) | Industry conference |
| [ISWC](https://iswc-conf.org/) | Academic conference (SW/KG) |
| [ESWC](https://www.eswc-conferences.org/) | European academic conference |
| [WOP Workshop](http://ontologydesignpatterns.org/wiki/WOP:Main) | Ontology design patterns workshop |

---

## Schema

Each entry in [`data/entries.json`](data/entries.json) follows this schema:

```json
{
  "id": "owl-2",
  "name": "OWL 2 Web Ontology Language",
  "url": "https://www.w3.org/TR/owl2-overview/",
  "github_url": null,
  "description": "W3C standard for authoring ontologies with description-logic semantics.",
  "maintainer": "W3C",
  "category": "Foundational Standards & Specifications",
  "subcategory": "Ontology Language",
  "school_of_thought": "Description Logics",
  "tags": ["owl", "description-logic", "ontology", "reasoning", "w3c"],
  "type": "specification",
  "license": "W3C Document License",
  "year_introduced": 2004,
  "current_version": "2 (2012)",
  "status": "active",
  "stars_approx": null,
  "editorial_notes": "The descriptive logic substrate for nearly every formal ontology used in industry...",
  "key_concepts": ["classes", "object properties", "datatype properties", "axioms", "OWL DL", "OWL EL", "OWL QL", "OWL RL"],
  "related_entries": ["rdf-11", "shacl", "protege", "hermit-reasoner"],
  "added_date": "2026-05-31"
}
```

### Field Reference

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | URL-safe slug |
| `name` | string | Display name |
| `url` | string | Canonical homepage / spec URL |
| `github_url` | string \| null | GitHub repo if applicable |
| `description` | string | 1-2 sentence description |
| `maintainer` | string | Organization or named maintainers |
| `category` | string | Primary category (see above) |
| `subcategory` | string | Specific classification within category |
| `school_of_thought` | string | Intellectual lineage / research program |
| `tags` | string[] | Topic tags for cross-referencing |
| `type` | string | Kind of artifact: specification, ontology, vocabulary, knowledge-base, platform, tool, library, methodology, white-paper, framework, pattern-catalog, code-system, classification, lexical-resource, book, conference, workshop, school-of-thought, reference-model, metathesaurus, thesaurus, consortium |
| `license` | string | License or "Unknown" |
| `year_introduced` | integer | First public release year |
| `current_version` | string | Latest version / release identifier |
| `status` | string | active, mature, historical, canonical, archived, etc. |
| `stars_approx` | string \| null | Approximate GitHub stars when applicable |
| `editorial_notes` | string | Editorial commentary |
| `key_concepts` | string[] | 4-8 named concepts worth knowing |
| `related_entries` | string[] | IDs of related entries in this catalog |
| `added_date` | string | Date added |

Live GitHub stats fields (added by `scripts/refresh_stats.py` when run):

| Field | Type | Description |
|-------|------|-------------|
| `stars_count` | integer | Live star count |
| `forks_count` | integer | Live fork count |
| `last_commit_date` | string | Date of last push (YYYY-MM-DD) |
| `open_issues_count` | integer | Open issues |
| `is_archived` | boolean | Whether the repo is archived |
| `watchers_count` | integer | Watchers |
| `created_year` | integer | Repo creation year |

---

## How to Use

### Browse the data

- **JSON**: [`data/entries.json`](data/entries.json) — full structured data
- **CSV**: [`data/entries.csv`](data/entries.csv) — flat format (arrays pipe-delimited)
- **Tags**: [`data/tags.json`](data/tags.json) — tag taxonomy with entry IDs

### Filter with jq

```bash
# All foundational standards
jq '[.[] | select(.category == "Foundational Standards & Specifications")]' data/entries.json

# Everything in the OBO Foundry school
jq '[.[] | select(.school_of_thought == "OBO Foundry") | .name]' data/entries.json

# All white papers and methodologies
jq '[.[] | select(.type | IN("white-paper", "methodology"))]' data/entries.json

# Find every entry tagged with "shacl"
jq '[.[] | select(.tags | index("shacl"))]' data/entries.json
```

### Load in Python

```python
import json

with open("data/entries.json") as f:
    entries = json.load(f)

# All BFO-aligned entries
bfo_aligned = [e for e in entries if "bfo" in (e.get("tags") or [])]
print(f"{len(bfo_aligned)} BFO-aligned entries")
```

### Load in pandas

```python
import pandas as pd

df = pd.read_csv("data/entries.csv")
print(df.groupby("school_of_thought").size().sort_values(ascending=False))
```

---

## Live Stats

GitHub stats for entries with a `github_url` can be refreshed via:

```bash
GITHUB_TOKEN=ghp_xxxxx python scripts/refresh_stats.py
python scripts/generate_csv.py
```

A monthly GitHub Actions workflow at [`.github/workflows/refresh.yml`](.github/workflows/refresh.yml) does this automatically on the first of each month.

---

## Highlights

See [HIGHLIGHTS.md](HIGHLIGHTS.md) for the **top 20 must-know entries** with extended commentary — the curriculum if you're new to the field.

---

## Roadmap

See [PLAN.md](PLAN.md) for the planned expansion: more domain ontologies, KG-LLM patterns, ontology alignment tools, a relationship graph between entries, and case studies.

---

## Contributing

Suggestions welcome. To propose an addition:

1. Verify the resource exists and is meaningful to the field
2. Check it's not already included (search `data/entries.json`)
3. Open an issue with:
   - URL (and GitHub URL if applicable)
   - Suggested category, subcategory, and school of thought
   - Brief editorial note on why it should be included
4. Or submit a PR adding the entry to `data/entries.json` and regenerating the CSV with `scripts/generate_csv.py`

### Quality guidelines

- Prefer canonical / first-party sources over derivative summaries
- Include the white paper or specification, not the blog post about it
- Editorial notes should explain **why it matters**, not just **what it is**
- Tags and `related_entries` are the glue — populate them generously

---

## Related Projects

- **[ListVerse](https://github.com/williamrthomas/listverse)** — Curated meta-directory of awesome-list repositories
- **[MapVerse](https://github.com/williamrthomas/mapverse)** — Curated directory of mapping and geospatial resources
- **[Dataverse](https://github.com/williamrthomas/dataverse)** — Curated collection of important datasets
- **[DataViz Codex](https://github.com/williamrthomas/dataviz-codex)** — Living codex of data visualization

---

## License

This work is licensed under [CC BY 4.0](LICENSE). You are free to share and adapt the data with attribution.
