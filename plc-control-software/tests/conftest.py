import pytest

@pytest.fixture(scope="module")
def setup_plc_control():
    # Setup code for PLC control tests
    pass

@pytest.fixture
def sample_data():
    # Provide sample data for tests
    return {
        "input": [1, 2, 3],
        "expected_output": [3, 2, 1]
    }