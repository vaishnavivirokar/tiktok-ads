from enum import Enum

class AgentState(Enum):
    START = 1
    AUTHENTICATED = 2
    CAMPAIGN = 3
    CREATIVE = 4
    MUSIC = 5
    VALIDATION = 6
    SUBMISSION = 7
