# DH-TRACE

**DH-TRACE (Digital Health: Technology, Research And Clinical Evidence)** is an ontology framework that connects patents, clinical trial records and scholarly articles in digital health. Every connection between documents is recorded both as a direct relation and as a link record that states whether the connection is *documented* (stated in a source) or *curated* (established by manual comparison), its basis, how it was verified, and the documents it was derived from.

Release 1.1. Author: Iqra Khan.

This repository accompanies the paper *DH-TRACE: An Ontology-Based Framework for Modeling Knowledge Flow Across Patents, Clinical Trials, and Scholarly Articles*.

## Contents

| Folder | File | Description |
|---|---|---|
| `ontologies/` | `DH-PTO.rdf` | Digital Health Patent Ontology |
| | `DH-CTO.rdf` | Digital Health Clinical Trial Ontology |
| | `DH-RPO.rdf` | Digital Health Research Paper Ontology |
| | `DH-KFO.rdf` | Digital Health Knowledge Flow Ontology, the integration ontology; imports the three source ontologies |
| | `catalog-v001.xml` | Maps the import IRIs of DH-KFO to the local files, so Protégé resolves the imports |
| `shapes/` | `DH-shapes.ttl` | The 13 SHACL shapes |
| `queries/` | `competency_questions.rq` | SPARQL queries for the 28 competency questions, with the expected number of rows |
| `evaluation/` | `OOPS_results.md` | OOPS! pitfall results and the action taken for each |
| | `validate.py` (root) | Reproduces the SHACL validation and competency-question results |

The ontologies contain the populated STARS-ADHD case (AKL-T01 / EndeavorRx): patent US 10,559,221 B2, trials NCT02674633 and NCT03649074, and the publications reporting them.

## Opening the ontologies in Protégé

Open `ontologies/DH-KFO.rdf`. Protégé reads `catalog-v001.xml` in the same folder and loads the three source ontologies from the local files. Each source ontology can also be opened on its own.

## Reproducing the results

```bash
pip install rdflib pyshacl
python validate.py
```

Expected output: the data conforms to all SHACL shapes, and all 28 competency questions return the expected number of rows. The queries can also be run one at a time in Protégé's SPARQL tab.

## License

The ontologies and accompanying files are released under the [Creative Commons Attribution 4.0 International license (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

## Citation

If you use DH-TRACE, please cite the paper (citation to be added on publication).
