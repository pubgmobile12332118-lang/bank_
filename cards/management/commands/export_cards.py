import csv
from django.core.management.base import BaseCommand
from cards.models import Card


class Command(BaseCommand):
    help = "Export cards to CSV"

    def add_arguments(self, parser):
        parser.add_argument('--status', type=str)
        parser.add_argument('--phone', type=str)
        parser.add_argument('--card_number', type=str)

    def handle(self, *args, **kwargs):

        queryset = Card.objects.all()

        if kwargs['status']:
            queryset = queryset.filter(status=kwargs['status'])

        if kwargs['phone']:
            queryset = queryset.filter(phone__icontains=kwargs['phone'])

        if kwargs['card_number']:
            queryset = queryset.filter(card_number__icontains=kwargs['card_number'])

        with open('cards_export.csv', 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Card Number', 'Expire', 'Phone', 'Status', 'Balance'])

            for card in queryset:
                writer.writerow([
                    card.card_number,
                    card.expire,
                    card.phone,
                    card.status,
                    card.balance
                ])

        self.stdout.write(self.style.SUCCESS("Export completed"))
