from pathlib import Path

from pydantic_xml import BaseXmlModel


def read[S](file: Path, model: type[S]) -> S | None:
    if not file.exists():
        return None

    content = file.read_text(encoding="utf-8")
    return model.from_xml(content)


def write(file: Path, model: BaseXmlModel) -> Path:
    # Create directory if it does not exists
    file.parent.mkdir(parents=True, exist_ok=True)

    content = model.to_xml(pretty_print=True, skip_empty=True)
    file.write_bytes(content)
    return file
