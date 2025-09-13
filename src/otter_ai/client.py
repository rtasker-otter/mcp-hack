import requests
import logging

logger = logging.getLogger(__name__)

class OtterAIClient:
    """
    A client for interacting with the Otter.ai API.
    """
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.otter.ai/v2"

    def get_meeting_details(self, meeting_id):
        """
        Fetches the details of a meeting from the Otter.ai API.
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}"
        }
        # This is a placeholder URL. The actual API endpoint might be different.
        # You will need to consult the Otter.ai API documentation for the correct endpoint.
        url = f"{self.base_url}/meetings/{meeting_id}"

        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()  # Raise an exception for bad status codes
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"An error occurred while calling the Otter.ai API: {e}", exc_info=True)
            return None
