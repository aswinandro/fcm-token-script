import json
from google.oauth2 import service_account
from google.auth.transport.requests import Request

## Replace with the path to your downloaded JSON file
# By default, this uses the placeholder file. Download your own from Firebase Console and update the path below.
SERVICE_ACCOUNT_FILE = './service-account-placeholder.json'
SCOPES = ['https://www.googleapis.com/auth/firebase.messaging']

def get_fcm_v1_access_token():
    """Generates a short-lived OAuth 2.0 access token for the FCM v1 API."""
    try:
        credentials = service_account.Credentials.from_service_account_file(
            SERVICE_ACCOUNT_FILE,
            scopes=SCOPES
        )
        request = Request()
        credentials.refresh(request)
        return credentials.token
    except Exception as e:
        print(f"Error generating token: {e}")
        return None

access_token = get_fcm_v1_access_token()
print(f"FCM V1 ACCESS TOKEN: {access_token}")