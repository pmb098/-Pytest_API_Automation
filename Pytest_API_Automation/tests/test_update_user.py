from utils.api_client import APIClient
from utils.read_config import ReadConfig
from test_data.payloads import update_user_payload

BASE_URL = ReadConfig.get_base_url()

def test_update_user(logger):

    response = APIClient.put(
        f"{BASE_URL}/users/2",
        update_user_payload
    )

    logger.info(f"Update Response: {response.text}")

    assert response.status_code == 200