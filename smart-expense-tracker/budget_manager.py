from database import load_settings, save_settings


def set_monthly_budget(amount):
    settings = load_settings()
    settings["monthly_budget"] = amount
    save_settings(settings)


def get_monthly_budget():
    settings = load_settings()
    return settings.get("monthly_budget", None)
