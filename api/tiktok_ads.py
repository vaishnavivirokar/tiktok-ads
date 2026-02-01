from api.mock_api import validate_music_id, submit_ad


def check_music(music_id):
    return validate_music_id(music_id)


def create_ad(payload):
    return submit_ad(payload)
