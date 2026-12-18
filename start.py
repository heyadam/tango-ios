"""Make an independent design system from a fresh copy of the iOS template."""
import json
import re
import sys
import uuid
from pathlib import Path
from urllib.parse import quote

if len(sys.argv) != 3:
    sys.exit('Usage: python3 start.py "My Library" owner/repository')
name, repo = sys.argv[1].strip(), sys.argv[2]
if not re.fullmatch(r"[\w][\w .-]*", name) or name.lower() == "ios":
    sys.exit("Choose a distinct library name using letters, numbers, spaces, periods or dashes.")
if not re.fullmatch(r"[\w-]+/[\w.-]+", repo, re.ASCII) or repo.lower() == "heyadam/tango-ios":
    sys.exit("Supply your own GitHub owner/repository.")

root = Path(__file__).resolve().parent
original = root / "iOS.tangolibrary"
target = root / (name + ".tangolibrary")
manifest = json.loads((original / "library.json").read_text())
ids = [manifest["system"]["id"], *manifest["components"]]
mapping = {old: str(uuid.uuid4()).upper() for old in ids}

# Keep patch and view IDs stable. Replace definition IDs in the manifest,
# component instances, graph nodes, and definition filenames together.
def remap(value):
    if isinstance(value, dict):
        return {key: remap(item) for key, item in value.items()}
    if isinstance(value, list):
        return [remap(item) for item in value]
    return mapping.get(value, value)

target.mkdir()
(target / "components").mkdir()
for source in original.rglob("*.json"):
    data = remap(json.loads(source.read_text()))
    if source.name == "library.json":
        data["system"]["name"] = name
    dest = target / source.relative_to(original)
    dest = dest.with_stem(mapping.get(source.stem, source.stem))
    dest.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")

base = "https://heyadam.github.io/tango/install/"
link = base + "#repo=" + repo + "&branch=main&path=" + quote(target.name)
(root / "README.md").write_text(
    f"# {name}\n\n[![Install in Tango]({base}badge.svg)]({link})\n\n"
    f"Open `{target.name}` in Tango to edit the components. Commit the complete package to main.\n"
)
print(f"Created {target.name} and updated the README. The original iOS package remains untouched.")
