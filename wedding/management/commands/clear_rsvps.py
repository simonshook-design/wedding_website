from django.core.management.base import BaseCommand
from wedding.models import RSVP


class Command(BaseCommand):
    help = 'Delete all RSVP entries from the database.'

    def handle(self, *args, **options):
        count = RSVP.objects.count()
        RSVP.objects.all().delete()
        self.stdout.write(self.style.SUCCESS(f'Deleted {count} RSVP(s).'))
