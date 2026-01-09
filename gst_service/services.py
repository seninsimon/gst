import requests
from django.core.cache import cache
from decouple import config

class SandboxGSTService:
    BASE_URL = "https://api.sandbox.co.in"
    
    @staticmethod
    def get_access_token():
        # Tokens are valid for 24 hours. We cache it for 23 to be safe.
        token = cache.get('sandbox_gst_token')
        if token:
            return token

        auth_url = f"{SandboxGSTService.BASE_URL}/authenticate"
        headers = {
            "x-api-key": config('SANDBOX_API_KEY'),
            "x-api-secret": config('SANDBOX_API_SECRET'),
            "x-api-version": "1.0.0"
        }
        
        try:
            response = requests.post(auth_url, headers=headers, timeout=10)
            response.raise_for_status()
            new_token = response.json().get('access_token')
            
            # Save to Django cache (requires CACHES setup in settings.py)
            cache.set('sandbox_gst_token', new_token, 60 * 60 * 23)
            return new_token
        except Exception as e:
            print(f"Auth Error: {e}")
            return None

    @staticmethod
    def search_gstin(gstin):
        token = SandboxGSTService.get_access_token()
        if not token:
            return {"error": "Authentication failed"}

        search_url = f"{SandboxGSTService.BASE_URL}/gst/compliance/public/gstin/search"
        headers = {
            "Authorization": token,
            "x-api-key": config('SANDBOX_API_KEY'),
            "x-api-version": "1.0.0",
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.post(search_url, json={"gstin": gstin}, headers=headers, timeout=10)
            return response.json()
        except Exception as e:
            return {"error": str(e)}