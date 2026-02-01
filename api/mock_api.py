def submit_ad_mock(payload):
    """
    Simulate TikTok Ads API submission
    """
    return {"ad_id": "ad_12345"}

def validate_music_mock(music_id):
    """
    Simulate music ID validation
    """
    if music_id.startswith("music_"):
        return True
    return False
