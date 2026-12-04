from pathlib import Path

from pydantic_xml import BaseXmlModel


def read[S](dir: Path, file_name: str, model: type[S]) -> S | None:
    if not (file := (dir / file_name)).exists():
        return None

    content = file.read_text(encoding="utf-8")
    return model.from_xml(content)


def write(dir: Path, file_name: str, model: BaseXmlModel) -> Path:
    # Create directory if it does not exists
    dir.mkdir(parents=True, exist_ok=True)

    content = model.to_xml(pretty_print=True, skip_empty=True)
    (file := dir / file_name).write_bytes(content)
    return file
