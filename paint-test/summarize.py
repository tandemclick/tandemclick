"""Summarize the published input plans without replaying them."""
import json
from pathlib import Path

print("Model | Clicks | Drags | Intermediate points")
for path in sorted(Path(__file__).parent.glob("*.json")):
    steps = json.loads(path.read_text(encoding="utf-8"))
    clicks = sum(step["tool"] == "click" for step in steps)
    paths = [step["args"]["path"] for step in steps if step["tool"] == "drag"]
    print(path.stem, clicks, len(paths), sum(map(len, paths)), sep=" | ")
