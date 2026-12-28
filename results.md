# Results

## Which landlord has the most properties rated E, F or G, and how many?

Query: `queries/q1_most_poor_ratings.rq`

```sparql
PREFIX ex: <http://example.org/schema/>

SELECT ?landlord ?total
WHERE {
  {
    SELECT (MAX(?count) AS ?most)
    WHERE {
      SELECT ?other (COUNT(?home) AS ?count)
      WHERE {
        ?home ex:landlord ?other ;
              ex:rating ?grade .
        FILTER (?grade IN ("E", "F", "G"))
      }
      GROUP BY ?other
    }
  }
  {
    SELECT ?company (COUNT(?property) AS ?total)
    WHERE {
      ?property ex:landlord ?company ;
                ex:rating ?rating .
      FILTER (?rating IN ("E", "F", "G"))
    }
    GROUP BY ?company
  }
  FILTER (?total = ?most)
  ?company ex:name ?landlord .
}
ORDER BY ?landlord
```

| landlord | total |
| --- | --- |
| Wrenfield Homes | 16 |

## How many properties have no energy certificate?

Query: `queries/q2_no_certificate.rq`

```sparql
PREFIX ex: <http://example.org/schema/>

SELECT (COUNT(?property) AS ?total)
WHERE {
  ?property a ex:Property .
  FILTER NOT EXISTS { ?property ex:rating ?rating }
}
```

| total |
| --- |
| 110 |

## How many properties does Harrowfell Group control, directly or through other companies?

Query: `queries/q3_harrowfell_control.rq`

```sparql
PREFIX ex: <http://example.org/schema/>

SELECT (COUNT(DISTINCT ?property) AS ?total)
WHERE {
  ?group ex:name "Harrowfell Group" .
  ?property ex:landlord/ex:ownedBy* ?group .
}
```

| total |
| --- |
| 228 |
