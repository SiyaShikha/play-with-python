from collections import defaultdict
from datetime import datetime
from typing import List, Dict

def is_valid_timestamp(value: str) -> bool:
    try:
        datetime.fromisoformat(value)
        return True
    except ValueError:
        return False
    
def is_valid_level(value: str) -> bool:
    return value in {"INFO", "WARN", "ERROR"}

def parse_logs(logs: List[str]) -> Dict[str, List[str]]:
    """
    Parses log entries and groups messages by log level.

    Each log entry must follow the format:
    "<timestamp> <level> <message>"

    Malformed logs are safely ignored.
    """
    result = defaultdict(list)
    print(result)

    for log in logs:
        parts = log.split(" ", 2)
        if len(parts) != 3:
            continue

        timestamp, level, message = parts

        if not is_valid_level(level):
            continue

        if not is_valid_timestamp(timestamp):
            continue

        result[level].append(message)

    return dict(result)