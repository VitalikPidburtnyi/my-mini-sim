from importlib.resources import files

from my_mini_sim.models import get_title


def test_get_title():
    result = get_title()
    assert isinstance(result, str)
    assert result == "Mini simulation is here."


def test_default_resource():
    assert (files("my_mini_sim") / "data" / "defaults.txt").read_text().strip() == "check"


def test_save_title_to_tmp_path(tmp_path):
    target = tmp_path / "output.txt"
    target.write_text(get_title())
    assert target.exists()
    assert target.read_text() == get_title()
