import requests
from requests.auth import HTTPBasicAuth
from config.settings import settings

class AllegroAuth:
    def __init__(self):
        self.token = None

    def get_access_token(self) -> str:
        """Pobiera lub odświeża token autoryzacyjny z Allegro API."""
        if self.token:
            # W wersji produkcyjnej warto zaimplementować sprawdzanie czasu wygaśnięcia tokenu (TTL)
            return self.token

        auth = HTTPBasicAuth(settings.CLIENT_ID, settings.CLIENT_SECRET)
        headers = {"Content-Type": "application/x-www-form-urlencoded"}
        data = {"grant_type": "client_credentials"}

        response = requests.post(settings.AUTH_URL, auth=auth, headers=headers, data=data)
        
        if response.status_code == 200:
            token_data = response.json()
            self.token = token_data.get("access_token")
            return self.token
        else:
            raise PermissionError(f"Błąd autoryzacji Allegro: {response.status_code} - {response.text}")