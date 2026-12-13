"""Refresh the README's daily-log section with the latest log entries."""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
LOG_DIR = ROOT / "daily-log"
MAX_ENTRIES = 5

entries = sorted(
    (p for p in LOG_DIR.rglob("*.md") if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.md", p.name)),
    key=lambda p: p.name,
    reverse=True,
)

lines = [f"**Days logged:** {len(entries)}", ""]
for p in entries[:MAX_ENTRIES]:
    first = p.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
    lines.append(f"- [{first}]({p.relative_to(ROOT).as_posix()})")
if not entries:
    lines.append("- First entry coming soon.")

block = "<!-- LOG:START -->\n" + "\n".join(lines) + "\n<!-- LOG:END -->"
text = README.read_text(encoding="utf-8")
new = re.sub(r"<!-- LOG:START -->.*?<!-- LOG:END -->", block, text, flags=re.S)
if new != text:
    README.write_text(new, encoding="utf-8")
    print("README updated")
else:
    print("README already up to date")
