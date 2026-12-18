# OOPS! results

Each ontology was scanned with the OOPS! online scanner (https://oops.linkeddata.es) with all pitfalls selected. DH-KFO was scanned on its own; the source ontologies were scanned separately. No critical pitfall was reported.

| Pitfall | Level | DH-PTO | DH-CTO | DH-RPO | DH-KFO | Action |
|---|---|---|---|---|---|---|
| P10 Missing disjointness | Important | – | reported | reported | – | Corrected (upper categories declared pairwise disjoint); not reported after re-scan |
| P11 Missing domain or range | Important | 25 | 22 | 29 | 2 | Retained: all cases are reused properties; every property defined in DH-TRACE has a domain and range |
| P12 Equivalent properties not declared | Important | 1 | – | 1 | – | Retained: dcterms:identifier / schema:identifier (PTO) and dcterms:isPartOf / schema:isPartOf (RPO) express different relations |
| P04 Unconnected elements | Minor | 5 | 6 | 2 | – | Retained: upper and shared anchor classes |
| P08 Missing annotations | Minor | 37 | 38 | 38 | 15 | Retained: all cases are reused terms |
| P13 Inverse not declared | Minor | 16 | 26 | 37 | 11 | Retained: inverses declared where needed |
| P22 Naming conventions | Minor | ontology | ontology | ontology | ontology | Retained: individuals are named after source identifiers |
