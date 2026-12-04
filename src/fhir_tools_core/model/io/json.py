from pathlib import Path

from pydantic import BaseModel


def read[T](file: Path, model: type[T]) -> T | None:
    if not file.exists():
        return None

    content = file.read_text(encoding="utf-8")
    return model.model_validate_json(content)


def write(file: Path, model: BaseModel) -> Path:
    # Create directory if it does not exists
    file.parent.mkdir(parents=True, exist_ok=True)

    content = model.model_dump_json(indent=4, by_alias=True)
    file.write_text(content, encoding="utf-8")
    return file
