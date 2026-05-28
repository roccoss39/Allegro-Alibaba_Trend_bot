import requests
from core.auth import AllegroAuth
from config.settings import settings

class AllegroClient:
    def __init__(self, auth_service: AllegroAuth):
        self.auth_service = auth_service
        self.base_url = settings.API_BASE_URL

    def _get_headers(self) -> dict:
        token = self.auth_service.get_access_token()
        return {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.allegro.public.v1+json",
            "Content-Type": "application/vnd.allegro.public.v1+json"
        }

    def get(self, endpoint: str, params: dict = None) -> dict:
        """Uniwersalna metoda do zapytań GET."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = requests.get(url, headers=self._get_headers(), params=params)
        
        if response.status_code == 200:
            return response.json()
        else:
            response.raise_for_status()