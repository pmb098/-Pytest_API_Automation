from utils.api_client import APIClient
from utils.read_config import ReadConfig

BASE_URL = ReadConfig.get_base_url()

def test_delete_user(logger):

    # Create user first
    payload = {
        "name": "Pavitra",
        "job": "QA"
    }

    create_response = APIClient.post(
        f"{BASE_URL}/users",
        payload
    )

    print(create_response.json())

    # Delete first user (index 0)
    response = APIClient.delete(f"{BASE_URL}/users/0")

    print(response.status_code)
    print(response.text)

    logger.info("User deleted")

    assert response.status_code == 200