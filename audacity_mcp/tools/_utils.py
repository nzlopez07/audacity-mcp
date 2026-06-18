import json
from typing import Any


def parse_json_response(response: str) -> Any:
    """Extract and parse the JSON payload from a GetInfo response."""
    idx = response.find("BatchCommand finished:")
    json_str = response[:idx].strip() if idx != -1 else response.strip()
    return json.loads(json_str) if json_str else None


