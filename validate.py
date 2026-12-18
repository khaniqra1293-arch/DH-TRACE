"""Reproduce the SHACL validation and competency-question results reported in the paper.
Requires: pip install rdflib pyshacl
Usage:    python validate.py
"""
import re, rdflib, pyshacl

FILES = ["ontologies/DH-PTO.rdf", "ontologies/DH-CTO.rdf",
         "ontologies/DH-RPO.rdf", "ontologies/DH-KFO.rdf"]

g = rdflib.Graph()
for f in FILES:
    g.parse(f)
print(f"Loaded {len(g)} triples from {len(FILES)} ontologies")

shapes = rdflib.Graph().parse("shapes/DH-shapes.ttl")
conforms, _, report = pyshacl.validate(g, shacl_graph=shapes, inference="rdfs")
print("SHACL conforms:", conforms)
if not conforms:
    print(report)

text = open("queries/competency_questions.rq", encoding="utf-8").read()
prefixes = "\n".join(l for l in text.splitlines() if l.strip().upper().startswith("PREFIX"))
ok = 0
blocks = re.split(r"\n(?=# *CQ\d)", text)
for b in blocks:
    m = re.match(r"# *(CQ\d\.\d)[^\n]*\[expected rows: (\d+)", b)
    if not m:
        continue
    cq, expected = m.group(1), int(m.group(2))
    q = b if "PREFIX" in b else prefixes + "\n" + b
    n = len(list(g.query(q)))
    ok += n == expected
    print(f"{cq}: {n} rows (expected {expected}) {'OK' if n == expected else 'MISMATCH'}")
print(f"{ok} of 28 competency questions returned the expected number of rows")
