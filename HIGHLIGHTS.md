# Highlights — The Knowledge Ontologies Curriculum

The top 20 entries from the catalog, organized as a reading and tooling curriculum. If you're new to the field, work through these in roughly this order.

---

## I. The Definitions (start here)

### 1. [A Translation Approach to Portable Ontology Specifications (Gruber 1993)](https://tomgruber.org/writing/onto-design.pdf)
The paper that gave computer science its working definition of "ontology" — *an explicit specification of a conceptualization*. Also the source of the five design criteria (clarity, coherence, extendability, minimal encoding bias, minimal ontological commitment) that still guide engineering choices.

### 2. [Formal Ontology and Information Systems (Guarino 1998)](http://www.loa.istc.cnr.it/old/Papers/FOIS98.pdf)
Guarino's careful distinction between formal ontology and other conceptual artifacts. The companion to Gruber — read both before you write your first class hierarchy.

### 3. [The Semantic Web (Berners-Lee, Hendler, Lassila 2001)](https://www.scientificamerican.com/article/the-semantic-web/)
The vision document. Twenty-five years later, the agent scenarios haven't fully arrived but every line shaped a research program.

### 4. [Linked Data Design Principles (Berners-Lee 2006)](https://www.w3.org/DesignIssues/LinkedData.html)
Four rules, less than 1000 words, that launched the Linked Data movement.

---

## II. The Standards

### 5. [RDF 1.1](https://www.w3.org/TR/rdf11-concepts/)
The triple model is the substrate. Even if you end up working in property graphs, you'll read RDF datasets your whole career.

### 6. [OWL 2](https://www.w3.org/TR/owl2-overview/)
Description-logic ontology language. The three profiles (EL, QL, RL) matter — pick the right tractability/expressivity trade-off for the job.

### 7. [SHACL](https://www.w3.org/TR/shacl/)
The closed-world validation language. Fills the gap OWL's open-world semantics intentionally left open.

### 8. [SPARQL 1.1](https://www.w3.org/TR/sparql11-query/)
The SQL of the Semantic Web. The `SERVICE` clause for federated queries is the killer feature people miss.

### 9. [JSON-LD](https://www.w3.org/TR/json-ld11/)
The pragmatic on-ramp. Makes Schema.org adoption tractable across every major search engine.

---

## III. The Foundational Ontologies

### 10. [BFO (Basic Formal Ontology)](https://basic-formal-ontology.org/)
The most-adopted upper ontology in the scientific world. ISO/IEC 21838-2 standardized in 2020. The continuant/occurrent split is the spine of the OBO Foundry.

### 11. [OBO Foundry](https://obofoundry.org/)
The most successful ontology engineering ecosystem ever built. Smith, Ashburner, Mungall, and Bada's 2007 Nature Biotech paper is the founding document. 250+ interoperable ontologies under shared principles.

---

## IV. The Knowledge Graphs

### 12. [Wikidata](https://www.wikidata.org/)
The largest collaboratively-edited knowledge base in the world. CC0 data, qualifier-rich statements, and the Wikibase platform underneath are all worth studying.

### 13. [Schema.org](https://schema.org/)
The most-deployed ontology on earth. Tens of millions of websites use it for structured data — the reference for pragmatic, industry-driven vocabulary design.

### 14. [Introducing the Knowledge Graph (Google 2012)](https://blog.google/products/search/introducing-knowledge-graph-things-not/)
*Things, not strings.* The blog post that mainstreamed "knowledge graph" as an industry term.

### 15. [Knowledge Graphs Survey (Hogan et al. 2021)](https://arxiv.org/abs/2003.02320)
The 130-page survey that unified the Semantic Web, NLP, and graph DB perspectives. The reference modern survey of the field.

---

## V. The Tools

### 16. [Protégé](https://protege.stanford.edu/)
If you've authored an OWL ontology, you've used Protégé. The plugin ecosystem (ELK, HermiT, Cellfie, OntoGraf) is what makes it indispensable.

### 17. [ROBOT + Ontology Development Kit](https://robot.obolibrary.org/)
ROBOT turned ontology engineering into proper software engineering. Combined with ODK, you get a working CI-driven ontology project in one command.

### 18. [Apache Jena](https://jena.apache.org/) (or [RDFLib](https://rdflib.readthedocs.io/) for Python)
The Swiss Army knife of RDF. Fuseki is the SPARQL endpoint server that ships with it.

### 19. [Neo4j](https://neo4j.com/)
The default property graph DB. Cypher (now GQL ISO standard) is the most ergonomic graph query language for developers. The `n10s` plugin bridges to RDF when you need it.

---

## VI. The Methodology

### 20. [LOT (Linked Open Terms)](https://lot.linkeddata.es/) + [Ontology 101 (Noy & McGuinness)](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf)

Read Noy & McGuinness's seven-step paper for the classic structure, then LOT for how to do it in 2026 — agile cycles, Git, CI/CD, WIDOCO docs, OOPS! pitfall scanning, and continuous publication.

---

## Honorable Mentions

If you finish the top 20, the next layer to absorb:

- **[SNOMED CT](https://www.snomed.org/)** + **[FHIR](https://hl7.org/fhir/)** — if you do any healthcare work, this stack is mandatory
- **[OntoClean (Guarino & Welty 2002)](https://www.cs.vu.nl/~guus/papers/Guarino02b.pdf)** — the rigorous taxonomy-quality framework
- **[Ontology Design Patterns](http://ontologydesignpatterns.org/)** — patterns turn ontology engineering from art into craft
- **[Ontop](https://ontop-vkg.org/)** + **[R2RML/RML](https://www.w3.org/TR/r2rml/)** — for any project that needs to query relational data as RDF
- **[GraphRAG (Microsoft)](https://microsoft.github.io/graphrag/)** — the most influential 2024-2025 release in the KG-meets-LLM space
- **[Industry-Scale Knowledge Graphs (Noy et al. 2019)](https://cacm.acm.org/research/industry-scale-knowledge-graphs/)** — the industry-side complement to the academic survey
- **[LinkML](https://linkml.io/)** — the pragmatic polyglot schema language exploding in NIH-funded data projects
- **[Semantic Web for the Working Ontologist (Allemang, Hendler, Gandon)](https://www.morganclaypoolpublishers.com/catalog_Orig/product_info.php?products_id=1546)** — if you read one book, read this one

---

## What's Not Here (and Why)

A few intentional omissions worth flagging:

- **No specific GNN library** — the embedding/representation-learning side of KGs (TransE, RotatE, GraphSAGE, PyG, DGL) is a related but distinct field
- **No specific Industry LLM-KG products** — the space is moving too fast; we track the techniques (GraphRAG, LlamaIndex KG) instead
- **No NoSQL document stores** — they're not knowledge graphs even when used for graph-shaped data
- **Limited blockchain / decentralized identity coverage** — DIDs and Verifiable Credentials touch this space but are their own field

These are deliberate boundaries to keep the catalog focused on knowledge ontologies and the structured-semantics tradition rather than the broader graph-data world.
