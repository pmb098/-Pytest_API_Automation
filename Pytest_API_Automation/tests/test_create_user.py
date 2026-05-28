from utils.api_client import APIClient
from utils.read_config import ReadConfig
from test_data.payloads import create_user_payload

BASE_URL = ReadConfig.get_base_url()

def test_create_user(logger):

    response = APIClient.post(
        f"{BASE_URL}/users",
        create_user_payload
    )

    logger.info(f"Create Response: {response.text}")

    assert response.status_code == 201

    response_json = response.json()

    assert response_json["name"] == "Pavitra"