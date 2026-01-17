from collections import defaultdict

def aggregate_errors(logs: list[tuple[int, str, str]]) -> dict[str, int]:
    """
    Aggregates error messages from logs and counts their occurrences.
    """
    error_dict = defaultdict(int)
    for log in logs:
        if log[1] == "ERROR":
            error_dict[log[2]] += 1
    return error_dict


logs = [
    (1, "INFO", "Service started"),
    (2, "ERROR", "DB connection failed"),
    (3, "INFO", "Retrying"),
    (4, "ERROR", "DB connection failed"),
    (5, "WARN", "Low memory"),
]

print(aggregate_errors(logs))