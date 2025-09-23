from pathlib import Path

def test_repo_smoke():
    # Basic smoke test to ensure repo structure is present
    assert Path("app.py").exists()
    assert Path("src").exists()
