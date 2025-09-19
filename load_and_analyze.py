import json
from gemini_api import analyze_component

with open("components.json") as f:
    components = json.load(f)

for c in components:
    name = c["name"]
    summary = analyze_component(name)
    print(f"{name}: {summary}\n")
def flag_outdated(summary: str) -> str:
    if "outdated" in summary.lower():
        return "⚠️ This component might be outdated. Consider alternatives."
    return "✅ Component looks good."

# Integrate in load_and_analyze.py
for c in components:
    name = c["name"]
    summary = analyze_component(name)
    flag = flag_outdated(summary)
    print(f"{name}: {summary}\n{flag}\n")
