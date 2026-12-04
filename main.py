import filecmp
import shutil
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).parent
OUT_DIR = ROOT / "docs"
PATTERNS_DIR = ROOT / "data" / "patterns"
VIDEOS_DIR = ROOT / "data" / "videos"
PERFORMANCES_DIR = ROOT / "data" / "performances"

REPO_URL = "https://github.com/Eatkin/cigar-box-central"


def copy_static() -> None:
    src = ROOT / "static"
    dest = OUT_DIR / "static"
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(src, dest)


def copy_pattern_videos(pattern: dict, dest_dir: Path) -> None:
    filenames = {v["video"] for v in pattern.get("variants") or [] if v.get("video")}
    if pattern.get("video"):
        filenames.add(pattern["video"])

    video_dir = VIDEOS_DIR / pattern["slug"]
    for filename in filenames:
        src = video_dir / filename
        dest = dest_dir / filename
        # data/videos/ is gitignored, so on a fresh clone only the committed
        # copy under docs/ exists. Keep it rather than failing the build.
        if not src.exists() and dest.exists():
            continue
        if dest.exists() and filecmp.cmp(src, dest, shallow=False):
            continue
        shutil.copyfile(src, dest)


def load_patterns() -> list[dict]:
    patterns = [
        yaml.safe_load(path.read_text()) for path in sorted(PATTERNS_DIR.glob("*.yaml"))
    ]
    return sorted(patterns, key=lambda pattern: pattern["title"])


def load_performances() -> list[dict]:
    performances = [
        yaml.safe_load(path.read_text()) for path in sorted(PERFORMANCES_DIR.glob("*.yaml"))
    ]
    return sorted(performances, key=lambda performance: performance["title"])


def main() -> None:
    OUT_DIR.mkdir(exist_ok=True)
    copy_static()

    env = Environment(loader=FileSystemLoader(ROOT / "templates"))
    env.globals["repo_url"] = REPO_URL
    patterns = load_patterns()

    (OUT_DIR / "index.html").write_text(
        env.get_template("index.html").render(base_url="")
    )

    patterns_dir = OUT_DIR / "patterns"
    patterns_dir.mkdir(exist_ok=True)
    (patterns_dir / "index.html").write_text(
        env.get_template("patterns.html").render(base_url="../", patterns=patterns)
    )

    pattern_template = env.get_template("pattern.html")
    for pattern in patterns:
        pattern_dir = patterns_dir / pattern["slug"]
        pattern_dir.mkdir(exist_ok=True)
        copy_pattern_videos(pattern, pattern_dir)
        (pattern_dir / "index.html").write_text(
            pattern_template.render(base_url="../../", pattern=pattern)
        )

    performances = load_performances()
    performances_dir = OUT_DIR / "performances"
    performances_dir.mkdir(exist_ok=True)
    (performances_dir / "index.html").write_text(
        env.get_template("performances.html").render(
            base_url="../", performances=performances
        )
    )

    (OUT_DIR / ".nojekyll").touch()

    print(f"Built site to {OUT_DIR}")


if __name__ == "__main__":
    main()
