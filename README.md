# FCM Token Script

A simple Python script to generate a short-lived OAuth 2.0 access token for Firebase Cloud Messaging (FCM) v1 API using a Google service account.

---

## Features
- Generates an FCM v1 access token using your service account JSON file
- Prints the access token to the console

---


## Prerequisites
- Python 3.6 or higher
- A Google Cloud service account JSON key file with Firebase Admin SDK permissions

---

## Getting Your Firebase Service Account JSON File
1. Go to the [Google Firebase Console](https://console.firebase.google.com/).
2. Select your project.
3. Click the gear icon next to "Project Overview" and select **Project settings**.
4. Go to the **Service accounts** tab.
5. Click **Generate new private key** and confirm to download the JSON file.
6. Save this file in your project directory (e.g., `orgname-projectname-firebase-adminsdk-xxxx.json`).

---

## Installation
1. **Clone or download this repository**
2. **Install required Python packages:**

```powershell
pip install -r requirements.txt
```

---

## Usage

1. Place your Firebase Admin SDK service account JSON file in the project directory. By default, a placeholder file named `service-account-placeholder.json` is provided. Replace it with your actual downloaded file and update the filename in `fcm.py` if needed.
2. Edit `fcm.py` if your JSON file has a different name or path.
3. Run the script:

```powershell
python fcm.py
```

4. The script will output your FCM v1 access token:

```
FCM V1 ACCESS TOKEN: <your_token_here>
```

---

## Customization
- To use a different service account file, change the `SERVICE_ACCOUNT_FILE` variable in `fcm.py`.

---

## Security Notice
- **Never share your service account JSON file publicly.**
- Store credentials securely and restrict permissions as needed.

---

## License
This project is provided for educational and internal use. See [LICENSE](LICENSE) if available.
