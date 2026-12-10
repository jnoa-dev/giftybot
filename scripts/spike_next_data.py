"""Spike: inspecciona el bloque __NEXT_DATA__ de una pagina de listado guardada."""

import json
import re
import sys
from pathlib import Path
from typing import Any


def load_next_data(path: str) -> dict[str, Any]:
    html = Path(path).read_text(encoding="utf-8", errors="replace")
    match = re.search(
        r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.DOTALL
    )
    if match is None:
        sys.exit("No se encontro __NEXT_DATA__")
    data: dict[str, Any] = json.loads(match.group(1))
    return data


def main(path: str) -> None:
    props = load_next_data(path)["props"]["pageProps"]
    results = props.get("results", [])
    print("site:", props.get("site"))
    print("pagination:", props.get("pagination"))
    print("resultados en la pagina:", len(results))
    for item in results[:8]:
        prices = [(p.get("type"), p.get("price")) for p in item.get("prices", [])]
        name = str(item.get("displayName", "?"))[:50]
        print(name, "|", item.get("brand"), "|", item.get("sellerName"), "|", prices)
    if results:
        print("claves del primer resultado:", sorted(results[0]))


if __name__ == "__main__":
    main(sys.argv[1])
