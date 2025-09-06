from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.users"   # полный Python-путь
    label = "users"       # 👈 именно это будет app_label
