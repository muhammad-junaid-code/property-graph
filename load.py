import csv
from pathlib import Path
from urllib.parse import quote

from rdflib import RDF, SKOS, Graph, Literal, Namespace

from names import company_key, display_name

FOLDER = Path(__file__).parent
EX = Namespace("http://example.org/schema/")
COMPANY = Namespace("http://example.org/company/")
PROPERTY = Namespace("http://example.org/property/")


def read_rows(filename):
    with open(FOLDER / "data" / filename, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def add_company(graph, name):
    company = COMPANY[quote(company_key(name))]
    graph.add((company, RDF.type, EX.Company))
    graph.add((company, EX.name, Literal(display_name(name))))
    graph.add((company, SKOS.altLabel, Literal(name)))
    return company


def build_graph():
    graph = Graph()
    graph.bind("ex", EX)
    graph.bind("company", COMPANY)
    graph.bind("property", PROPERTY)

    for row in read_rows("companies.csv"):
        company = add_company(graph, row["company"])
        owner = add_company(graph, row["owned_by"])
        graph.add((company, EX.ownedBy, owner))

    for row in read_rows("properties.csv"):
        home = PROPERTY[row["id"].strip()]
        graph.add((home, RDF.type, EX.Property))
        graph.add((home, EX.address, Literal(row["address"].strip())))
        graph.add((home, EX.area, Literal(row["area"].strip())))
        graph.add((home, EX.landlord, add_company(graph, row["landlord"])))
        rating = row["rating"].strip()
        if rating:
            graph.add((home, EX.rating, Literal(rating)))

    return graph


def main():
    graph = build_graph()
    graph.serialize(FOLDER / "graph.ttl", format="turtle", encoding="utf-8")
    properties = len(set(graph.subjects(RDF.type, EX.Property)))
    companies = len(set(graph.subjects(RDF.type, EX.Company)))
    print(f"Saved graph.ttl: {len(graph)} triples, {properties} properties, {companies} companies")


if __name__ == "__main__":
    main()
