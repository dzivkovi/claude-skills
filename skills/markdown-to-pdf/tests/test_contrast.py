"""Print contrast stays at WCAG AAA (7:1) for every text color the renderer uses.

Run: uv run --with pytest --with reportlab --with markdown pytest skills/markdown-to-pdf/tests -q
"""

import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "print_markdown.py"
spec = importlib.util.spec_from_file_location("print_markdown", SCRIPT)
pm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pm)

WHITE = "#ffffff"
CODE_BACKGROUND = "#f6f6f6"


def test_contrast_ratio_known_values():
    assert pm.contrast_ratio("#000000", "#ffffff") == pytest.approx(21.0)
    assert pm.contrast_ratio("#ffffff", "#ffffff") == pytest.approx(1.0)
    # Order does not matter.
    assert pm.contrast_ratio("#777777", "#ffffff") == pytest.approx(pm.contrast_ratio("#ffffff", "#777777"))


def test_default_accent_is_aaa_on_every_surface():
    for background in (WHITE, CODE_BACKGROUND, pm.DARKEST_TEXT_BACKGROUND):
        assert pm.contrast_ratio(pm.DEFAULT_ACCENT, background) >= pm.AAA_MIN_CONTRAST, background


def test_stamp_gray_is_aaa_on_white():
    level = round(pm.STAMP_GRAY * 255)
    stamp = f"#{level:02x}{level:02x}{level:02x}"
    assert pm.contrast_ratio(stamp, WHITE) >= pm.AAA_MIN_CONTRAST


def test_every_style_text_color_is_aaa_on_every_surface():
    pytest.importorskip("reportlab")
    styles = pm.make_styles(pm.DEFAULT_ACCENT)
    for name, style in styles.items():
        text = "#" + style.textColor.hexval()[2:]
        surfaces = {WHITE, pm.DARKEST_TEXT_BACKGROUND}
        if style.backColor is not None:
            surfaces = {"#" + style.backColor.hexval()[2:]}
        for background in surfaces:
            ratio = pm.contrast_ratio(text, background)
            assert ratio >= pm.AAA_MIN_CONTRAST, f"{name}: {text} on {background} is {ratio:.2f}:1"


def test_low_contrast_accent_warns(tmp_path, capsys):
    pytest.importorskip("reportlab")
    source = tmp_path / "doc.md"
    source.write_text("# Title\n\nA [link](https://example.com).\n", encoding="utf-8")
    pm.main([str(source), "--out", str(tmp_path / "doc.pdf"), "--accent", "#c96442"])
    assert "below the 7:1 print-contrast floor" in capsys.readouterr().err
