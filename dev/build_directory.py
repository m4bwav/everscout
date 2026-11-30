"""Build directory/: the Markdown/JSON-only copy of everscout submitted to the Claude directory.

The directory accepts only Markdown, text, JSON, YAML and raster images from
non-Verified organizations, so the CLI, templates, tests and evals stay in the
full repository. Run: python dev/build_directory.py
"""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "directory"
ALLOWED = {".md", ".txt", ".json", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".gif", ".webp"}
SKIP_NAMES = {"agents.md", "claude.md", "claude.local.md"}

NOTE = """# everscout (directory edition)

Skills, the knowledge base and the starter beats only. The standard-library
CLI (`scripts/everscout.py`) that fetches feeds, tallies signals and lints
notes, plus tests and evals, lives in the full repository:
https://github.com/m4bwav/everscout. Where a skill runs `everscout.py`, clone
that repository and run it from there.

"""


def copy_tree(src: Path, dst: Path) -> int:
    n = 0
    for f in src.rglob("*"):
        if not f.is_file() or f.suffix.lower() not in ALLOWED or f.name.lower() in SKIP_NAMES:
            continue
        if f.stat().st_size > 250_000:
            raise SystemExit(f"too big for the directory: {f}")
        t = dst / f.relative_to(src)
        t.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, t)
        n += 1
    return n


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / ".claude-plugin").mkdir(parents=True)
    n = sum(copy_tree(ROOT / d, OUT / d) for d in ("skills", "kb", "beats"))
    meta = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    meta["description"] = (
        "Name any subject and get a scout for it: everscout researches where the subject lives online, "
        "writes a beat (watch list, vocabulary, question bank, searches), distils paraphrased notes from "
        "forums, feeds and papers at each platform's polite pace, writes trend reports and a sourced "
        "baseline study, answers questions like a reporter on the beat, and drafts respectful questions "
        "to makers that you post by hand. The feed-reading CLI, tests and evals are in the GitHub repository."
    )
    (OUT / ".claude-plugin/plugin.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    shutil.copy2(ROOT / ".claude-plugin/icon.png", OUT / ".claude-plugin/icon.png")
    shutil.copy2(ROOT / "LICENSE", OUT / "LICENSE")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    (OUT / "README.md").write_text(NOTE + readme, encoding="utf-8")
    total = sum(1 for p in OUT.rglob("*") if p.is_file())
    if total > 512:
        raise SystemExit(f"{total} files, over the 512 limit")
    print(f"directory/: {total} files ({n} from skills, kb and beats)")


if __name__ == "__main__":
    main()
