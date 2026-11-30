"""Synthetic tools; deliberately not exposed through the API yet."""

def search_catalogue(query: str) -> list[str]:
    products = ["demo laptop", "demo monitor", "demo keyboard"]
    return [item for item in products if query.casefold() in item.casefold()]
