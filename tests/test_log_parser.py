from log_parser import parse_logs

def test_parse_logs_with_valid_entries():
    logs = [
        "2024-01-01 INFO User logged in",
        "2024-01-01 ERROR Database connection failed",
        "2024-01-01 INFO User requested data",
        "2024-01-02 WARN Disk space low",
        "2024-01-02 ERROR Timeout occurred"
    ]
    expected_output = {
        "INFO": ["User logged in", "User requested data"],
        "ERROR": ["Database connection failed", "Timeout occurred"],
        "WARN": ["Disk space low"]
    }
    assert parse_logs(logs) == expected_output

def test_parse_logs_with_malformed_entries():
    logs = [
        "2024-01-01 INFO User logged in",
        "Malformed log entry without proper format",
        "2024-01-01 ERROR Database connection failed",
        "2024-01-02 WARN Disk space low",
        "Another bad log"
    ]
    expected_output = {
        "INFO": ["User logged in"],
        "ERROR": ["Database connection failed"],
        "WARN": ["Disk space low"]
    }
    assert parse_logs(logs) == expected_output