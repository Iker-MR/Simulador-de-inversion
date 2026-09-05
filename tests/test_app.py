from pathlib import Path

from streamlit.testing.v1 import AppTest

APP_PATH = Path(__file__).resolve().parent.parent / "app.py"


def test_app_boots_without_exception():
    at = AppTest.from_file(str(APP_PATH))
    at.run()
    assert not at.exception


def test_sidebar_inputs_have_help():
    at = AppTest.from_file(str(APP_PATH))
    at.run()
    assert len(at.sidebar.number_input) >= 1
    for widget in at.sidebar.number_input:
        assert widget.help
    for widget in at.sidebar.slider:
        assert widget.help


def test_download_button_present_without_exception():
    at = AppTest.from_file(str(APP_PATH))
    at.run()
    assert not at.exception
    download_buttons = at.get("download_button")
    assert len(download_buttons) >= 1
