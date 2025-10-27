import pathlib
import sys

sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

from app import add


def test_add():
    assert add(2, 3) == 5
