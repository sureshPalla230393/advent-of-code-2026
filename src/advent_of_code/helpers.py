from pathlib import Path


def read_input_txt_as_list(input_txt_path) -> list[str]:
    return [
        l
        for l in Path(input_txt_path).read_text(encoding="utf-8").splitlines()
        if l.strip()
    ]
