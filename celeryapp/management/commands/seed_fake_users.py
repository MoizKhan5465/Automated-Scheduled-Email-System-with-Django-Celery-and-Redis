from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.db import transaction


class Command(BaseCommand):
    help = "Seed the auth_user table with fake Gmail users."

    def add_arguments(self, parser):
        parser.add_argument(
            "--count",
            type=int,
            default=50,
            help="Minimum number of users to create, including moizedits@gmail.com.",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        total_count = max(options["count"], 50)
        generated_count = total_count - 1

        first_names = [
            "Aarav",
            "Aisha",
            "Anaya",
            "Arjun",
            "Diya",
            "Ishaan",
            "Kabir",
            "Meera",
            "Maya",
            "Neha",
            "Rahul",
            "Riya",
            "Sara",
            "Vihaan",
            "Zoya",
        ]
        last_names = [
            "Shah",
            "Khan",
            "Patel",
            "Gupta",
            "Verma",
            "Singh",
            "Mehta",
            "Rao",
            "Sethi",
            "Malik",
        ]

        records = [
            {
                "username": "moizedits",
                "email": "moizedits@gmail.com",
                "first_name": "Moiz",
                "last_name": "Edits",
            }
        ]

        for index in range(1, generated_count + 1):
            first_name = first_names[(index - 1) % len(first_names)]
            last_name = last_names[(index - 1) % len(last_names)]
            username = f"user{index:02d}"
            records.append(
                {
                    "username": username,
                    "email": f"{username}@gmail.com",
                    "first_name": first_name,
                    "last_name": last_name,
                }
            )

        created = 0
        updated = 0

        for record in records:
            user, was_created = User.objects.get_or_create(
                username=record["username"],
                defaults={
                    "email": record["email"],
                    "first_name": record["first_name"],
                    "last_name": record["last_name"],
                },
            )

            if was_created:
                user.set_unusable_password()
                user.save(update_fields=["password"])
                created += 1
                continue

            fields_to_update = []
            if user.email != record["email"]:
                user.email = record["email"]
                fields_to_update.append("email")
            if user.first_name != record["first_name"]:
                user.first_name = record["first_name"]
                fields_to_update.append("first_name")
            if user.last_name != record["last_name"]:
                user.last_name = record["last_name"]
                fields_to_update.append("last_name")

            if fields_to_update:
                user.save(update_fields=fields_to_update)
                updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {len(records)} Gmail users: {created} created, {updated} updated."
            )
        )