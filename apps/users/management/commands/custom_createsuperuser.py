from django.contrib.auth.management.commands.createsuperuser import Command as BaseCommand

class Command(BaseCommand):
    help = "Создание суперпользователя с нужным порядком полей"

    def add_arguments(self, parser):
        super().add_arguments(parser)

    def handle(self, *args, **options):
        # Переопределяем порядок: first_name, phone, email, password
        if not options.get('interactive'):
            super().handle(*args, **options)
            return

        from django.contrib.auth import get_user_model
        User = get_user_model()

        # Сначала имя
        first_name = input("Имя: ")
        phone = input("Телефон: ")
        email = input("Email: ")
        password = None
        while not password:
            password = input("Пароль: ")
            if not password:
                print("Пароль обязателен!")

        User.objects.create_superuser(
            phone=phone,
            first_name=first_name,
            email=email,
            password=password
        )
        print("Суперпользователь создан!")
