import pytest
from unittest.mock import patch
from pydantic import ValidationError
from my_project.main import DataLifecycleManager, DataRetentionPolicy, DataMonitor


@pytest.fixture
def data_lifecycle_manager():
    return DataLifecycleManager()


@pytest.fixture
def mock_iceberg():
    with patch("my_project.main.ApacheIceberg") as mock:
        yield mock


@pytest.fixture
def mock_aws():
    with patch("my_project.main.aws_client") as mock:
        yield mock


def test_initialize_data_lifecycle_manager(data_lifecycle_manager):
    assert data_lifecycle_manager is not None


def test_data_retention_policy_creation():
    policy_data = {"name": "TestPolicy", "rules": [{"action": "archive", "days": 30}]}
    policy = DataRetentionPolicy(**policy_data)
    assert policy.name == "TestPolicy"
    assert len(policy.rules) == 1
    assert policy.rules[0].action == "archive"


def test_invalid_data_retention_policy():
    with pytest.raises(ValidationError):
        DataRetentionPolicy(name="InvalidPolicy", rules="not_a_list")


def test_data_archival(mock_iceberg, data_lifecycle_manager):
    mock_iceberg_instance = mock_iceberg.return_value
    mock_iceberg_instance.archive_data.return_value = True
    result = data_lifecycle_manager.archive_data("sample_dataset")
    assert result is True
    mock_iceberg_instance.archive_data.assert_called_once_with("sample_dataset")


def test_data_monitoring(mock_aws):
    mock_aws.return_value.get_data_events.return_value = [
        {"event": "archived", "dataset": "sample_dataset"}
    ]
    monitor = DataMonitor()
    events = monitor.get_data_events()
    assert len(events) == 1
    assert events[0]["event"] == "archived"
    assert events[0]["dataset"] == "sample_dataset"
