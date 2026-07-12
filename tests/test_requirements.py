import pathlib

def test_requirements_file_exists():
    assert pathlib.Path("requirements.txt").exists()

def test_requirements_content():
    content = pathlib.Path("requirements.txt").read_text().strip()
    assert content == "matplotlib"
