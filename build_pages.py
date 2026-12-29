"""Render Weekwise as a self-contained GitHub Pages directory."""
from pathlib import Path
from shutil import copyfile

from app import app
from study_planner import schedule

ROOT = Path(__file__).resolve().parent


def build(output):
    output.mkdir(parents=True, exist_ok=True)
    with app.test_request_context("/study-planner"):
        response = schedule(static_site=True)
        if response.status_code != 200:
            raise RuntimeError("Could not render the default study plan")
        (output / "index.html").write_bytes(response.get_data())

    for asset in ("weekwise.css", "weekwise.js", "schedule.js"):
        copyfile(ROOT / "study_planner" / "static" / asset, output / asset)


if __name__ == "__main__":
    build(ROOT / "_site")
