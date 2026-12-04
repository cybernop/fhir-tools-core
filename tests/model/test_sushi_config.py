from pathlib import Path

import yaml
from fhir_tools_core.model import sushi_config

TEST_FILE = "tests/files/sushi-config.yaml"


def test_read():
    file = Path(TEST_FILE).absolute()

    assert file.exists()

    content = yaml.safe_load(file.read_text("utf-8"))
    _ = sushi_config.SushiConfig.model_validate(content)
