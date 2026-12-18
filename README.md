# YOUR GUIDE TO COMPUTER SCIENCE

Feeling lost as a CS undergrad? Don't know where to start or where to focus next? This is a map of how the fields of computer science connect, built as a graph in [Relate by Neo4j](https://relatedb.ai).

![The Visualizer Graph](screenshots/graph.png)

## Use case

When you start a CS degree, everything shows up at once: algorithms, AI, security, graphics, web. Nobody tells you how they fit together or what to learn first. I was lost in exactly the same way, so I mapped the field to make it less confusing for myself and for other beginners.

The relationships are what matter here, not the list of topics:

- **Hidden foundations.** Linear Algebra quietly sits underneath both AI and graphics. Discrete Math sits underneath algorithms, databases, and cryptography.
- **Prerequisites across fields.** Web Security needs REST APIs, which belong to a different field. Network Security needs Cryptography *and* Computer Networks.
- **What unlocks what.** Learning Operating Systems opens the door to Computer Networks, System Design, Network Security, and Reverse Engineering.

## How do you actually USE this guide?

Running the program, a menu will appear at the terminal. One can:

1. **Explore a topic.** See what it needs directly, every foundation hiding underneath it, and what learning it unlocks.
2. **Tell it what you already know** and see what you can start right now and what is one step away.
3. **See how a field connects to other fields**, through the underlying foundations they share.
4. **See where a foundation is used**, like Linear Algebra or Discrete Math or calculus.
5. **Browse everything.**
6. **Open the graph in your browser** as an interactive picture you can drag and zoom.

## How it uses Relate

- **Mode:** directory (the `cs_map_2/` folder in this repo)
- **Why this mode:** An in-memory graph disappears when the program stops, so nobody could inspect it. A directory is saved on disk, so the same graph can be opened from Python (`main.py`) or from the terminal with `relate -d ./cs_map_2 "..."`. The graph is small, so one folder is plenty.
- **What the graph models:** CS fields, the topics inside them, and the foundations underneath.
  - Nodes: `Field` (7), `Topic` (28), `Foundation` (10)
  - Relationships: `PART_OF` (topic → field, 28 of them) and `REQUIRES` (topic → a foundation or another topic, 59 of them)

**Why a Graph is preferable to simple line connections in this case?** The answer to this is simple. One foundation contributes to multiple topics and thus to multiple fields. If someone asks "What skills should one learn before switching to Operating Systems?" means there must be some interlinked topics that only graphs can handle. Linear Algebra shows up behind AI and graphics at the same time, and a flat linear connection can't visualize that efficiently.

Example: (It is the same interpretation that will appear if we explore Neural Networks in the terminal):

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

Note: `main.py` deletes and rebuilds `cs_map_2/` every time it runs, so the data always matches the lists at the top of the script.


## Where the data lives

The persistent Relate store is the `cs_map_2/` folder in this repo. The data it holds comes from the lists at the top of `main.py` (`fields`, `foundations`, and `requires`).

- The connections are my own vision of how branches of computer science fits together, not the official curriculum. As a beginner myself, I understand there might arise debates regarding these connections.
- I designed the idea, chose the seven fields, and shaped the connections myself. I used an AI assistant (Claude) to help me debug the code.

## Links

- Demo video: [https://youtu.be/1gGE8u4C5Rw?si=8fBLVfapykkEhzYR]
- Devpost submission: [https://devpost.com/software/your-friendly-guide-to-the-world-of-computer-science#updates]

Built for the [Relate by Neo4j Hackathon](https://relate.devpost.com/).
