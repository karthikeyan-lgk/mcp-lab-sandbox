SESSION_MINUTES = 30


def expired(age_minutes):
    return age_minutes > SESSION_MINUTES
