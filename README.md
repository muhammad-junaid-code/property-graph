# Property knowledge graph

## Run

Put `companies.csv` and `properties.csv` in `data/` before running.

```
py -m pip install -r requirements.txt
py load.py
py run_queries.py
```

`load.py` builds `graph.ttl` from the CSV files in `data/`. `run_queries.py` runs the queries in `queries/` and writes `results.md`.

## Model and name cleaning

Properties and companies are RDF resources: each property links to its landlord, and each owned company links to its owner. A blank rating is not stored, so a property with no rating has no certificate. In both files, names that differ only by capitals, extra spaces or a final "Ltd" or "Limited" are the same company, and each original spelling is kept as `skos:altLabel`. Question 1 counts each landlord named on a property on its own, not added up by ownership group. Harrowfell control follows ownership links through any number of levels.

I used Claude to plan and write this.
