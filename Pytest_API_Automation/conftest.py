import pytest
from utils.logger import setup_logger

@pytest.fixture(scope="session")
def logger():
    return setup_logger()