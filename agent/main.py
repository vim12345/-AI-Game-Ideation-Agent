"""
Agent to merge mechanics from two games (from data/games.json) and produce ideas.
This is an offline agent that follows the assignment rules: it only uses mechanics present in the 7 source games
and creates five output ideas in the required format.

Usage:
    python main.py --count 5

Outputs:
    - sample_output/ideas.md (human-readable ideas)
    - sample_output/idea_#.png (generated mockup screenshots)
    - sample_output/ideas.json (structured output)
"""
import json, random, argparse, textwrap, os, sys
from pathlib import Path
# ensure parent folder is on sys.path so 'generator' package can be imported when running from /agent
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from generator.image_generator import create_mockup

BASE = Path(__file__).resolve().parent.parent
DATA = json.load(open(BASE / "data" / "games.json"))

def merge_two(game_a, game_b):
    """Create a merged idea dictionary using only mechanics/elements from the two games."""
    name = f"{game_a.split()[0]}{game_b.split()[0]} Mix"
    inspired = f"{game_a} + {game_b}"
    # Simple rules: pick template/layout from one, pick primary mechanics from both
    a = DATA[game_a]
    b = DATA[game_b]

    template = a["template"] if random.random() < 0.6 else b["template"]
    cont = f"{a['elements']['controllable']} and {b['elements']['controllable']}"
    targets = f"{a['elements']['targets']} and {b['elements']['targets']}"
    core_setup = {
        "layout": template,
        "inside_vs_outside": f"Inside: {cont}. Outside/Perimeter: {targets}.",
        "key_objects": f"Controllable: {cont}. Targets: {targets}."
    }

    rules = [
        f"Objects interact only by the matching rules present in {game_a} and {game_b}.",
        "Movement uses tap & drag or tap (based on source games).",
        "Matching/clearing conditions follow the source games (e.g., absorb matching colors, unload passengers, or collect threads)."
    ]

    objective = "Clear all targets using the combined mechanics within the level constraints (time or space) depending on level."
    challenge_source = "Combination of path planning, queue/space management and timing pressure from both source games."
    innovation = "A minimal, logical swap/merge of elements (for example: replace passenger queues with threads, or swap buses with holes) while keeping art style consistent."

    idea = {
        "name": name,
        "inspired_from": inspired,
        "core_setup": core_setup,
        "rules": rules,
        "objective": objective,
        "challenge_source": challenge_source,
        "innovation": innovation
    }
    return idea

def generate_ideas(count=5):
    games = list(DATA.keys())
    ideas = []
    used_pairs = set()
    for i in range(count):
        a,b = random.sample(games, 2)
        pair = tuple(sorted((a,b)))
        tries = 0
        while pair in used_pairs and tries < 20:
            a,b = random.sample(games, 2)
            pair = tuple(sorted((a,b)))
            tries += 1
        used_pairs.add(pair)
        idea = merge_two(a,b)
        ideas.append(idea)
    return ideas

def save_outputs(ideas):
    outdir = BASE / "sample_output"
    outdir.mkdir(exist_ok=True)
    md = []
    for idx, idea in enumerate(ideas, start=1):
        md.append(f"New OUTPUT IDEA {idx} — {idea['name']}\n")
        md.append(f"* Inspired from: {idea['inspired_from']}\n")
        md.append("* Core Setup:\n")
        md.append(f"   * {idea['core_setup']['layout']}\n")
        md.append(f"   * {idea['core_setup']['inside_vs_outside']}\n")
        md.append(f"   * {idea['core_setup']['key_objects']}\n\n")
        md.append("* Rules:\n")
        for r in idea['rules']:
            md.append(f"   * {r}\n")
        md.append("\n* Objective:\n")
        md.append(f"   * {idea['objective']}\n\n")
        md.append("* Challenge Source:\n")
        md.append(f"   * {idea['challenge_source']}\n\n")
        md.append("* Innovation:\n")
        md.append(f"   * {idea['innovation']}\n\n")
        imgpath = outdir / f"idea_{idx}.png"
        create_mockup(str(imgpath), idea_title=idea['name'], inspired=idea['inspired_from'])
        md.append(f"* [Generated Screenshot Image]({imgpath.name})\n\n---\n\n")
    with open(outdir / "ideas.md", "w") as f:
        f.write("".join(md))
    with open(outdir / "ideas.json","w") as f:
        json.dump(ideas, f, indent=2)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=5)
    args = parser.parse_args()
    ideas = generate_ideas(args.count)
    save_outputs(ideas)
    print(f"Generated {len(ideas)} ideas in sample_output/.")
