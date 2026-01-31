
from enum import Enum
PROFILE_ENDPOINTS = {
"STATIC":"/sc2/static/profile/{region_id}",
"METADATA":"/sc2/metadata/profile/{region_id}/{realm_id}/{profile_id}",
"PROFILE":"/sc2/profile/{region_id}/{realm_id}/{profile_id}",
"LADDER_SUMMARY":"/sc2/profile/{region_id}/{realm_id}/{profile_id}/ladder/summary",
"LADDER":"/sc2/profile/{region_id}/{realm_id}/{profile_id}/ladder/{ladder_id}"
}


LADDER_ENDPOINTS = {
    "GRAND_MASTER": "/sc2/ladder/grandmaster/{region_id}",
    "SEASON":"/sc2/ladder/season/{region_id}"
}

ACCOUNT_ENDPOINTS = {
    "PLAYER":"/sc2/player/{account_id}"
}



class Regions(Enum):
    US = 1
    EU = 2
    KO_TW = 3
    CN = 5