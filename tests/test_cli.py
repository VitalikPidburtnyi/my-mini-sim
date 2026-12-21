import subprocess
import sys
from pathlib import Path

from my_mini_sim.cli import main
from my_mini_sim.models import get_title


def test_cli_main_stdout(capsys):
    main()
    result = capsys.readouterr()
    assert result.out.strip() == get_title()
    assert result.err == ""


def test_cli_entrypoint_script():
    path = Path(sys.executable).with_name("my-mini-sim").resolve(strict=True)
    sp = subprocess.run([str(path)], capture_output=True, text=True, check=False)
    assert sp.returncode == 0
    assert sp.stdout.strip() == get_title()
    assert sp.stderr == ""


def test_cli_module_execution():
    sp = subprocess.run(
        [sys.executable, "-m", "my_mini_sim"], capture_output=True, text=True, check=False
    )
    assert sp.returncode == 0
    assert sp.stdout.strip() == get_title()
    assert sp.stderr == ""


def test_cli_version_flag():
    path = Path(sys.executable).with_name("my-mini-sim").resolve(strict=True)
    sp = subprocess.run([str(path), "--version"], capture_output=True, text=True, check=False)
    assert sp.returncode == 0
    assert sp.stdout.strip() == "0.1.0"
    assert sp.stderr == ""
