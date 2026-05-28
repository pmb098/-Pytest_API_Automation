from utils.api_client import APIClient
from utils.read_config import ReadConfig
from utils.schema_validator import validate_schema

BASE_URL = ReadConfig.get_base_url()

def test_get_users(logger):

    response = APIClient.get(f"{BASE_URL}/users?page=2")

    logger.info(f"Response: {response.text}")

    assert response.status_code == 200

    response_json = response.json()

    validate_schema(
        response_json,
        "schemas/user_schema.json"
    )

    assert isinstance(response_json, list)