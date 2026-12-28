from pathlib import Path

from rdflib import Graph

FOLDER = Path(__file__).parent
QUESTIONS = {
    "q1_most_poor_ratings": "Which landlord has the most properties rated E, F or G, and how many?",
    "q2_no_certificate": "How many properties have no energy certificate?",
    "q3_harrowfell_control": "How many properties does Harrowfell Group control, directly or through other companies?",
}


def markdown_table(headings, rows):
    lines = ["| " + " | ".join(headings) + " |", "|" + " --- |" * len(headings)]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines)


def main():
    graph = Graph().parse(FOLDER / "graph.ttl", format="turtle")
    sections = ["# Results"]
    for name, question in QUESTIONS.items():
        query = (FOLDER / "queries" / f"{name}.rq").read_text(encoding="utf-8")
        result = graph.query(query)
        headings = [str(variable) for variable in result.vars]
        rows = [[str(value) for value in row] for row in result]
        table = markdown_table(headings, rows)
        print(f"\n{question}\n{table}")
        sections.append(f"## {question}\n\nQuery: `queries/{name}.rq`\n\n```sparql\n{query.strip()}\n```\n\n{table}")
    (FOLDER / "results.md").write_text("\n\n".join(sections) + "\n", encoding="utf-8")
    print("\nSaved results.md")


if __name__ == "__main__":
    main()
