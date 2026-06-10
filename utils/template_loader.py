from pathlib import Path


def load_template(template_path: str) -> str:
    return Path(template_path).read_text(encoding="utf-8")
