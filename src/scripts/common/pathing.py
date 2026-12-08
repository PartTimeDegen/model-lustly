from pathlib import Path

import cv2

from scripts.typing import Image, Mask


def get_data(rel_path: str | Path) -> list[Path]:
    return [
        path
        for path in Path(f"src/data/{rel_path}").glob("*")
        if not str(path).endswith(".gitkeep")
        and not str(path).endswith(".Identifier")
    ]


def save_image(image: Image | Mask, path: str | Path) -> None:
    if isinstance(path, str):
        path = Path(path)

    path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(path, image)
