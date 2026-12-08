import json
from pathlib import Path

from scripts.common.pathing import get_data

# Types
Label = dict[str, dict[str, list[str]]]

# Path
versions = get_data("labels/schemas")


# --- Internal Functions --- #
def _flatten_dict(data: dict, parent_key: str = "", sep: str = "_") -> dict:
    flattened = {}
    for key, value in data.items():
        new_key = f"{parent_key}{sep}{key}" if parent_key else key
        if isinstance(value, dict):
            flattened.update(_flatten_dict(value, new_key, sep))
        else:
            flattened[new_key] = value
    return flattened


def _convert_names(data: Label) -> Label:
    for version, version_data in data.items():
        new_dict: dict[str, list[str]] = {}
        for key, value in version_data.items():
            key = key.upper()

            if key.endswith("-B"):  # Body -> Add Covered and Exposed
                key = key[: key.find("-")]
                new_dict[f"{key}_COVERED"] = value
                new_dict[f"{key}_EXPOSED"] = value
            else:
                new_dict[key] = value
        data[version] = new_dict
    return data


LABELS: dict[str, Label] = _convert_names(
    {
        path.stem: _flatten_dict(json.loads(path.read_text()))
        for path in versions
    }  # type: ignore
)


def build_labels():
    for key, value in LABELS.items():
        # Paths
        path_export = Path(
            f"src/data/labels/compiled_schema_exports/{key}.json"
        )
        path_vl_words = Path(f"src/data/labels/vl_word_lists/{key}.json")

        # Get Length
        print(f"- {key}\tsize={len(value)}")

        # Save Files
        path_export.write_text(json.dumps(value, indent=4))
        if not path_vl_words.exists():
            path_vl_words.write_text(json.dumps(value, indent=4))
