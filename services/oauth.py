def authenticate():
    # Simulated OAuth
    print(" Authenticating with TikTok...")
    token = "mock_access_token"

    if not token:
        return None, {
            "error": "OAuthFailed",
            "message": "Invalid client credentials"
        }

    return token, None
