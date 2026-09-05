from pathlib import Path

from streamlit.testing.v1 import AppTest

APP_PATH = Path(__file__).resolve().parent.parent / "app.py"


def test_app_boots_without_exception():
    at = AppTest.from_file(str(APP_PATH))
    at.run()
    assert not at.exception
