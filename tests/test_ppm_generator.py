"""Temel desen, girdi doğrulama ve PPM yazma fonksiyonları için kontroller."""
import builtins
import tempfile
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import ppm_generator as pg


def test_checkerboard():
    pixels = pg.satranc_deseni(4, 2, (0, 0, 0), (255, 255, 255), 1)
    assert pixels[0] == [(0, 0, 0), (255, 255, 255), (0, 0, 0), (255, 255, 255)]
    assert pixels[1] == [(255, 255, 255), (0, 0, 0), (255, 255, 255), (0, 0, 0)]


def test_stripes():
    pixels = pg.cizgili_desen(4, 2, [(255, 0, 0), (0, 0, 255)], False)
    assert pixels[0] == [(255, 0, 0), (255, 0, 0), (0, 0, 255), (0, 0, 255)]


def test_gradient():
    pixels = pg.gradyan_deseni(3, 1, (0, 0, 0), (255, 100, 50), True)
    assert pixels[0][0] == (0, 0, 0)
    assert pixels[0][-1] == (255, 100, 50)


def test_single_pixel_gradient():
    pixels = pg.gradyan_deseni(1, 1, (12, 34, 56), (200, 210, 220), True)
    assert pixels == [[(12, 34, 56)]]


def test_ppm_header():
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "test.ppm"
        pg.ppm_yaz(path, [[(255, 0, 0), (0, 255, 0)]])
        lines = path.read_text(encoding="ascii").splitlines()
        assert lines[:3] == ["P3", "2 1", "255"]


def test_filename_validation():
    answers = iter(["wrong name!", "valid_file"])
    original_input = builtins.input
    builtins.input = lambda _prompt: next(answers)
    try:
        assert pg.dosya_adi_oku() == "valid_file"
    finally:
        builtins.input = original_input


if __name__ == "__main__":
    test_checkerboard()
    test_stripes()
    test_gradient()
    test_single_pixel_gradient()
    test_ppm_header()
    test_filename_validation()
    print("Tum temel testler basarili.")
