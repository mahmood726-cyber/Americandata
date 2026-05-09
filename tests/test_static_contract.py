import py_compile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "americandata"


def test_american_data_script_compiles():
    py_compile.compile(str(SCRIPT), doraise=True)


def test_embedded_data_sources_are_declared():
    text = SCRIPT.read_text(encoding="utf-8")
    assert "EMBEDDED_DATA['Heart_Disease_Mortality_Data_Combined.csv']" in text
    assert "EMBEDDED_DATA['county_health_rankings_2023_comprehensive.csv']" in text
    assert "random_state=42" in text


def test_no_hardcoded_local_paths():
    text = SCRIPT.read_text(encoding="utf-8")
    forbidden = ("C" + ":/", "C" + ":\\", "D" + ":/", "D" + ":\\", "/Users/", "/home/")
    assert not any(marker in text for marker in forbidden)
