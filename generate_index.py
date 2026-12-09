import json
import re
from pathlib import Path
from urllib.parse import quote

GITHUB_USER = "wellingtonsuporte@gmail.com"
REPOSITORY = "azure-architecture-icons"
BRANCH = "main"

root = Path(__file__).resolve().parent

base_url = (
    f"https://raw.githubusercontent.com/"
    f"{GITHUB_USER}/{REPOSITORY}/{BRANCH}"
)

icons = []

for svg in sorted(root.rglob("*.svg")):

    relative = svg.relative_to(root)

    service = re.sub(
        r"^\d+-icon-service-",
        "",
        svg.stem,
        flags=re.IGNORECASE
    ).replace("-", " ")

    icons.append({
        "service": service,
        "category": svg.parent.name,
        "filename": svg.name,
        "path": relative.as_posix(),
        "url": (
            f"{base_url}/"
            f"{quote(relative.as_posix(), safe='/')}"
        )
    })

catalog = {
    "library": "Azure Architecture Icons",
    "version": "25",
    "total": len(icons),
    "icons": icons
}

output = root / "azure-icons-index.json"

output.write_text(
    json.dumps(
        catalog,
        indent=2,
        ensure_ascii=False
    ),
    encoding="utf-8"
)

print(f"Total de ícones: {len(icons)}")
print(f"Catálogo gerado: {output}")