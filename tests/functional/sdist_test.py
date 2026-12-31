import subprocess
import sys
import tarfile


def test_sdist_excludes_tests(tmp_path):
    subprocess.run(
        [
            sys.executable,
            "-m",
            "build",
            "--sdist",
            "--no-isolation",
            "-o",
            str(tmp_path),
        ],
        check=True,
    )
    (archive,) = tmp_path.glob("*.tar.gz")
    with tarfile.open(archive) as sdist:
        paths = {name.partition("/")[2] for name in sdist.getnames()}

    assert "src/h_pyramid_sentry/__init__.py" in paths
    assert not any(path.startswith("tests/") for path in paths)
