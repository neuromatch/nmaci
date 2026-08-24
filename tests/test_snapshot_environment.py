import os
import subprocess
import sys


def test_snapshot_detects_added_distribution(tmp_path):
    command = [sys.executable, "-m", "nmaci", "snapshot-environment"]
    before = subprocess.check_output(command, text=True)

    dist_info = tmp_path / "nmaci_canary-1.0.dist-info"
    dist_info.mkdir()
    (dist_info / "METADATA").write_text(
        "Metadata-Version: 2.1\n"
        "Name: nmaci-canary\n"
        "Version: 1.0\n",
        encoding="utf-8",
    )

    env = os.environ.copy()
    python_path = [str(tmp_path)]
    if env.get("PYTHONPATH"):
        python_path.append(env["PYTHONPATH"])
    env["PYTHONPATH"] = os.pathsep.join(python_path)
    after = subprocess.check_output(command, env=env, text=True)

    assert "nmaci-canary==1.0\n" not in before
    assert "nmaci-canary==1.0\n" in after
