"""External runtime lookup after splitting the data platform repository."""

from pathlib import Path

import pytest

from rp_app.library.tools import load_transfer


def test_missing_runtime_explains_how_to_configure_external_checkout(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError, match="Set RP_TELEOP_DIR") as error:
        load_transfer(tmp_path)
    assert str(tmp_path / "src/rp_teleop/recording/transfer.py") in str(error.value)
    assert "Mock mode" in str(error.value)


def test_transfer_loader_uses_configured_external_directory(tmp_path: Path) -> None:
    module = tmp_path / "src/rp_teleop/recording/transfer.py"
    module.parent.mkdir(parents=True)
    module.write_text("EXTERNAL_RUNTIME = True\n")
    assert load_transfer(tmp_path).EXTERNAL_RUNTIME is True
