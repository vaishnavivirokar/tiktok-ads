def validate_music(music_id):
    if music_id.startswith("invalid"):
        return False, "Music ID not approved for ads"
    return True, None


def submit_ad(payload, token):
    if token != "mock_access_token":
        return False, "Invalid or expired OAuth token"

    if payload["creative"]["music_id"] == "geo_blocked":
        return False, "Geo restriction: 403"

    return True, "Ad successfully submitted"
