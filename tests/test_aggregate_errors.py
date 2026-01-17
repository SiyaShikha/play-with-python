from src.aggregate_errors import aggregate_errors

def test_aggregate_errors():
    logs = [
        (1, "INFO", "Service started"),
        (2, "ERROR", "DB connection failed"),
        (3, "INFO", "Retrying"),
        (4, "ERROR", "DB connection failed"),
        (5, "WARN", "Low memory"),
        (6, "ERROR", "Timeout occurred"),
    ]
    expected_output = {
        "DB connection failed": 2,
        "Timeout occurred": 1
    }
    assert aggregate_errors(logs) == expected_output

def test_no_errors():
    logs = [
        (1, "INFO", "Service started"),
        (2, "WARN", "Low memory"),
        (3, "INFO", "Retrying"),
    ]
    expected_output = {}
    assert aggregate_errors(logs) == expected_output

def test_empty_logs():
    logs = []
    expected_output = {}
    assert aggregate_errors(logs) == expected_output