from build_pages import build


def test_build_exports_only_the_public_files(tmp_path):
    build(tmp_path)
    assert {path.name for path in tmp_path.iterdir()} == {
        "index.html", "weekwise.css", "weekwise.js", "schedule.js"
    }
    index = (tmp_path / "index.html").read_text(encoding="utf-8")
    assert "Example week" in index and "6h 45m" in index
    assert "/study-planner" not in index and 'method="post"' not in index
    for asset in ("weekwise.css", "weekwise.js", "schedule.js"):
        assert f'"./{asset}"' in index
        assert (tmp_path / asset).stat().st_size > 0
