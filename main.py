import os
import shutil
import json
import webbrowser
import relate

STORE = "./cs_map_2"

if os.path.exists(STORE):
    shutil.rmtree(STORE)

db = relate.connect(STORE)

fields = {
    "Theory & Algorithms": ["Sorting & Searching", "Graph Algorithms",
                            "Dynamic Programming", "Complexity Analysis"],
    "Systems": ["Operating Systems", "Computer Architecture",
                "Computer Networks", "Databases"],
    "Software Engineering & Design": ["Design Patterns", "Version Control",
                                      "Testing", "System Design"],
    "Web & App Development": ["Frontend", "Backend", "REST APIs", "Mobile Apps"],
    "AI & ML": ["Machine Learning", "Neural Networks", "NLP", "Computer Vision"],
    "Cybersecurity": ["Cryptography", "Network Security", "Web Security",
                      "Reverse Engineering"],
    "Graphics & Game Dev": ["Rendering", "Game Engines",
                            "Physics Simulation", "Animation"],
}

foundations = ["Linear Algebra", "Calculus", "Discrete Math",
               "Probability & Statistics", "C++", "Python",
               "Data Structures", "Networking Basics",
               "Command Line Basics", "Web Basics (HTML/CSS/JS)"]

requires = {
    # Theory & Algorithms
    "Sorting & Searching": ["Data Structures"],
    "Graph Algorithms": ["Data Structures", "Discrete Math", "Sorting & Searching"],
    "Dynamic Programming": ["Data Structures", "Discrete Math"],
    "Complexity Analysis": ["Discrete Math", "Sorting & Searching"],
    # Systems
    "Operating Systems": ["C++", "Data Structures", "Computer Architecture"],
    "Computer Architecture": ["Discrete Math"],
    "Computer Networks": ["Networking Basics", "Operating Systems"],
    "Databases": ["Data Structures", "Discrete Math"],
    # Software Engineering & Design
    "Design Patterns": ["C++"],
    "Version Control": ["Command Line Basics"],
    "Testing": ["Python", "Design Patterns"],
    "System Design": ["Databases", "Computer Networks", "Design Patterns"],
    # Web & App Development
    "Frontend": ["Web Basics (HTML/CSS/JS)"],
    "Backend": ["Python", "Databases", "REST APIs"],
    "REST APIs": ["Networking Basics", "Web Basics (HTML/CSS/JS)"],
    "Mobile Apps": ["Frontend", "REST APIs"],
    # AI & ML
    "Machine Learning": ["Probability & Statistics", "Python", "Linear Algebra"],
    "Neural Networks": ["Linear Algebra", "Calculus", "Machine Learning"],
    "NLP": ["Machine Learning", "Probability & Statistics"],
    "Computer Vision": ["Neural Networks", "Linear Algebra"],
    # Cybersecurity
    "Cryptography": ["Discrete Math", "Complexity Analysis"],
    "Network Security": ["Networking Basics", "Cryptography", "Computer Networks"],
    "Web Security": ["REST APIs", "Cryptography"],
    "Reverse Engineering": ["C++", "Computer Architecture", "Operating Systems"],
    # Graphics & Game Dev
    "Rendering": ["Linear Algebra", "C++"],
    "Game Engines": ["C++", "Rendering"],
    "Physics Simulation": ["Calculus", "Linear Algebra"],
    "Animation": ["Linear Algebra", "Rendering"],
}


for field, topics in fields.items():
    db.execute("CREATE (:Field {name: $name})", {"name": field})
    for topic in topics:
        db.execute("CREATE (:Topic {name: $name})", {"name": topic})

for foundation in foundations:
    db.execute("CREATE (:Foundation {name: $name})", {"name": foundation})


for field, topics in fields.items():
    for topic in topics:
        db.execute(
            "MATCH (t:Topic {name: $t}), (f:Field {name: $f}) "
            "CREATE (t)-[:PART_OF]->(f)",
            {"t": topic, "f": field},
        )

for topic, needed_list in requires.items():
    for needed in needed_list:
        kind = "Foundation" if needed in foundations else "Topic"
        db.execute(
            f"MATCH (a:Topic {{name: $a}}), (b:{kind} {{name: $b}}) "
            "CREATE (a)-[:REQUIRES]->(b)",
            {"a": topic, "b": needed},
        )

all_topics = [t for topics in fields.values() for t in topics]


def names(query, params, column):
    """Run a query and return one column as a plain list."""
    result = []
    for row in db.execute(query, params):
        result.append(row[column])
    return result


def show_list(title, items):
    print(f"\n{title}")
    if items:
        for item in items:
            print("  -", item)
    else:
        print("  (nothing)")


def pick(title, items):
    """Show a numbered list and return the item the user chose."""
    print(f"\n{title}")
    for i, item in enumerate(items, 1):
        print(f"  {i}. {item}")
    choice = input("Type a number: ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(items):
        return items[int(choice) - 1]
    print("That's not on the list.")
    return None


def explore_topic():
    topic = pick("Which topic?", all_topics)
    if topic is None:
        return
    p = {"n": topic}
    print(f"\n=== {topic} ===")

    show_list("Field:", names(
        "MATCH (:Topic {name: $n})-[:PART_OF]->(f) RETURN f.name", p, "f.name"))
    show_list("You need these first (direct):", names(
        "MATCH (:Topic {name: $n})-[:REQUIRES]->(r) RETURN r.name", p, "r.name"))
    show_list("Foundations hiding underneath it (everything, all the way down):", names(
        "MATCH (:Topic {name: $n})-[:REQUIRES*1..]->(r:Foundation) "
        "RETURN DISTINCT r.name", p, "r.name"))
    show_list("Other topics you must understand along the way:", names(
        "MATCH (:Topic {name: $n})-[:REQUIRES*1..]->(r:Topic) "
        "RETURN DISTINCT r.name", p, "r.name"))
    show_list("Learning this unlocks:", names(
        "MATCH (t:Topic)-[:REQUIRES*1..]->(:Topic {name: $n}) "
        "RETURN DISTINCT t.name", p, "t.name"))


def what_next():
    options = foundations + all_topics
    print("\nWhat do you already know? Pick from this list:")
    for i, item in enumerate(options, 1):
        print(f"  {i}. {item}")
    raw = input("Type numbers separated by commas (example: 3,6,7): ")

    known = set()
    for piece in raw.split(","):
        piece = piece.strip()
        if piece.isdigit() and 1 <= int(piece) <= len(options):
            known.add(options[int(piece) - 1])
    if not known:
        print("You didn't pick anything valid.")
        return

    needs = {}
    for row in db.execute("MATCH (t:Topic)-[:REQUIRES]->(r) RETURN t.name, r.name"):
        needs.setdefault(row["t.name"], []).append(row["r.name"])

    ready = []
    almost = []
    for topic in all_topics:
        if topic in known:
            continue
        missing = [r for r in needs.get(topic, []) if r not in known]
        if not missing:
            ready.append(topic)
        elif len(missing) == 1:
            almost.append(f"{topic}  (just missing: {missing[0]})")

    show_list("You can start these right now:", ready)
    show_list("You're one step away from these:", almost)


def field_links():
    field = pick("Which field?", list(fields.keys()))
    if field is None:
        return
    print(f"\n=== {field} ===")
    show_list("Its topics:", fields[field])

    shared = {}
    for row in db.execute(
        "MATCH (f:Field {name: $n})<-[:PART_OF]-(:Topic)-[:REQUIRES]->(x)"
        "<-[:REQUIRES]-(:Topic)-[:PART_OF]->(g:Field) "
        "RETURN DISTINCT g.name, x.name",
        {"n": field},
    ):
        if row["g.name"] != field:
            shared.setdefault(row["g.name"], []).append(row["x.name"])

    print("\nFields that share building blocks with it:")
    if not shared:
        print("  (none)")
    for other, things in shared.items():
        print(f"  - {other}  (both lean on: {', '.join(things)})")

    show_list("Topics from OTHER fields that this field's topics depend on:", names(
        "MATCH (:Field {name: $n})<-[:PART_OF]-(a:Topic)-[:REQUIRES]->(b:Topic)"
        "-[:PART_OF]->(g:Field) WHERE g.name <> $n "
        "RETURN DISTINCT b.name",
        {"n": field}, "b.name"))


def where_used():
    thing = pick("Which foundation?", foundations)
    if thing is None:
        return
    p = {"n": thing}
    show_list(f"Topics that need {thing} (directly or deeper down):", names(
        "MATCH (t:Topic)-[:REQUIRES*1..]->(:Foundation {name: $n}) "
        "RETURN DISTINCT t.name", p, "t.name"))
    show_list("Fields it quietly powers:", names(
        "MATCH (f:Field)<-[:PART_OF]-(:Topic)-[:REQUIRES*1..]->(:Foundation {name: $n}) "
        "RETURN DISTINCT f.name", p, "f.name"))


def browse():
    for field, topics in fields.items():
        print(f"\n{field}")
        for topic in topics:
            print("  -", topic)
    show_list("Foundations:", foundations)

def make_graph_page():
    """Read the graph out of Relate and draw it as a web page."""
    nodes = []
    styles = [("Field", "#f59e0b", 32), ("Topic", "#3b82f6", 18), ("Foundation", "#10b981", 24)]
    for label, color, size in styles:
        for row in db.execute(f"MATCH (n:{label}) RETURN n.name"):
            name = row["n.name"]
            nodes.append({"id": name, "label": name, "title": f"{label}: {name}",
                          "color": color, "size": size})

    edges = []
    for row in db.execute("MATCH (a:Topic)-[:PART_OF]->(b:Field) RETURN a.name, b.name"):
        edges.append({"from": row["a.name"], "to": row["b.name"],
                      "color": "#cbd5e1", "dashes": True})
    for row in db.execute("MATCH (a:Topic)-[:REQUIRES]->(b) RETURN a.name, b.name"):
        edges.append({"from": row["a.name"], "to": row["b.name"],
                      "arrows": "to", "color": "#ef4444"})

    page = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>CS Map</title>
<script src="https://cdn.jsdelivr.net/npm/vis-network@9.1.9/standalone/umd/vis-network.min.js"></script>
<style>
  body { margin: 0; font-family: sans-serif; }
  #graph { width: 100vw; height: 100vh; }
  #legend { position: fixed; top: 10px; left: 10px; background: white;
            padding: 10px 14px; border: 1px solid #ccc; border-radius: 8px;
            font-size: 14px; line-height: 1.6; }
  .dot { display: inline-block; width: 12px; height: 12px; border-radius: 50%; margin-right: 6px; }
</style>
</head>
<body>
<div id="legend">
  <b>CS Map</b><br>
  <span class="dot" style="background:#f59e0b"></span>Field<br>
  <span class="dot" style="background:#3b82f6"></span>Topic<br>
  <span class="dot" style="background:#10b981"></span>Foundation<br>
  <span style="color:#ef4444">&rarr;</span> arrow points to what it needs<br>
  Drag nodes, scroll to zoom, hover for details
</div>
<div id="graph"></div>
<script>
  var nodes = new vis.DataSet(__NODES__);
  var edges = new vis.DataSet(__EDGES__);
  var options = {
    nodes: { shape: "dot", font: { size: 14 } },
    edges: { smooth: false, width: 1.5 },
    physics: { barnesHut: { gravitationalConstant: -9000, springLength: 160 } },
    interaction: { hover: true }
  };
  new vis.Network(document.getElementById("graph"), { nodes: nodes, edges: edges }, options);
</script>
</body>
</html>"""
    page = page.replace("__NODES__", json.dumps(nodes))
    page = page.replace("__EDGES__", json.dumps(edges))

    with open("graph.html", "w", encoding="utf-8") as f:
        f.write(page)
    webbrowser.open("file://" + os.path.abspath("graph.html"))
    print("\nSaved graph.html and opened it in your browser.")


print("\nCS Map is ready: "
      f"{len(fields)} fields, {len(all_topics)} topics, {len(foundations)} foundations.")

while True:
    print("\n" + "-" * 50)
    print("What do you want to know?")
    print("  1. Explore a topic (what it needs, what it unlocks)")
    print("  2. I know some things. What can I learn next?")
    print("  3. How is a field connected to other fields?")
    print("  4. Where is a foundation (like Linear Algebra) used?")
    print("  5. Browse everything")
    print("  6. Open the graph in my browser")
    print("  0. Quit")
    choice = input("Your choice: ").strip()

    if choice == "1":
        explore_topic()
    elif choice == "2":
        what_next()
    elif choice == "3":
        field_links()
    elif choice == "4":
        where_used()
    elif choice == "5":
        browse()
    elif choice == "6":
        make_graph_page()    
    elif choice == "0":
        print("Bye!")
        break
    else:
        print("Please type 0, 1, 2, 3, 4, 5 or 6.")