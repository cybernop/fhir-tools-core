from pathlib import Path

from pydantic import BaseModel


def read[T](dir: Path, file_name: str, type: type[T]) -> T | None:
    if not (file := (dir / file_name)).exists():
        return None

    content = file.read_text(encoding="utf-8")
    return type.model_validate_json(content)


def write(dir: Path, file_name: str, model: BaseModel) -> Path:
    # Create directory if it does not exists
    dir.mkdir(parents=True, exist_ok=True)

    content = model.model_dump_json(indent=4, by_alias=True)
    (file := dir / file_name).write_text(content, encoding="utf-8")
    return file
