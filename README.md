# YOUR GUIDE TO COMPUTER SCIENCE

Feeling lost as a CS undergrad? Don't know where to start or where to focus next? This is a map of how the fields of computer science connect, built as a graph in [Relate by Neo4j](https://relatedb.ai).

![The Visualizer Graph](Screenshots/graph.png)

## Use case

When you start a CS degree, everything shows up at once: algorithms, AI, security, graphics, web. Nobody tells you how they fit together or what to learn first. I was lost in exactly the same way, so I mapped the field to make it less confusing for myself and for other beginners.

The relationships are what matter here, not the list of topics:

- **Hidden foundations.** Linear Algebra quietly sits underneath both AI and graphics. Discrete Math sits underneath algorithms, databases, and cryptography.
- **Prerequisites across fields.** Web Security needs REST APIs, which belong to a different field. Network Security needs Cryptography *and* Computer Networks.
- **What unlocks what.** Learning Operating Systems opens the door to Computer Networks, System Design, Network Security, and Reverse Engineering.

## How do you actually USE this guide?

Run the program and a menu appears. You can:

1. **Explore a topic.** See what it needs directly, every foundation hiding underneath it, and what learning it unlocks.
2. **Tell it what you already know** and see what you can start right now and what is one step away.
3. **See how a field connects to other fields**, through the underlying foundations they share.
4. **See where a foundation is used**, like Linear Algebra or Discrete Math.
5. **Browse everything.**
6. **Open the graph in your browser** as an interactive picture you can drag and zoom.

## How it uses Relate

- **Mode:** directory (the `cs_map_2/` folder in this repo)
- **Why this mode:** An in-memory graph disappears when the program stops, so nobody could inspect it. A directory is saved on disk, so the same graph can be opened from Python (`project.py`) or from the terminal with `relate -d ./cs_map "..."`. The graph is small, so one folder is plenty.
- **What the graph models:** CS fields, the topics inside them, and the foundations underneath.
  - Nodes: `Field` (7), `Topic` (28), `Foundation` (10)
  - Relationships: `PART_OF` (topic → field, 28 of them) and `REQUIRES` (topic → a foundation or another topic, 59 of them)

**Why a graph and not a list?** The useful answers come from following connections. A question like "what is hiding underneath Operating Systems?" means following chains of any length, which Relate's Cypher queries do in one line (`REQUIRES*1..`). Linear Algebra shows up behind AI and graphics at the same time, and a flat outline can't show that.

Example query (the same one the menu runs when you explore Neural Networks):

```cypher
MATCH (:Topic {name: 'Neural Networks'})-[:REQUIRES*1..]->(r:Foundation)
RETURN DISTINCT r.name
```

## Setup and run

**Prerequisites:** Python 3 and pip.

```bash
git clone https://github.com/rukayealamia24-spec/Relate_Project_By_RLamia.git
cd Relate_Project_By_RLamia
pip install relate-db
python3 main.py
```

Use the number keys to pick from the menu. Choose `6` to draw the graph in your browser (it saves `graph.html` and needs an internet connection to load the drawing library). Choose `0` to quit.

Note: `project.py` deletes and rebuilds `cs_map/` every time it runs, so the data always matches the lists at the top of the script.

**Optional: query the saved graph from the terminal.** Install the Relate CLI:

```bash
curl -sSfL https://relatedb.ai/install.sh | bash
```

If `relate` isn't found afterward, add `~/.local/bin` to your PATH. Then try:

```bash
relate -d ./cs_map "MATCH (t:Topic)-[:REQUIRES]->(:Foundation {name: 'Linear Algebra'}) RETURN t.name"
```

## Where the data lives

The persistent Relate store is the `cs_map/` folder in this repo. The data it holds comes from the lists at the top of `project.py` (`fields`, `foundations`, and `requires`). Edit those lists to change the map.

## Honest notes

- The connections are my own simplified view of how computer science fits together, not an official curriculum. Some links are debatable, and I'd love to hear where you disagree.
- I designed the idea, chose the seven fields, and shaped the connections myself. I used an AI assistant (Claude) to help me debug the code.

## Links

- Demo video: [add link here]
- Devpost submission: [add link here]

Built for the [Relate by Neo4j Hackathon](https://relate.devpost.com/).
