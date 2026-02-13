from django.core.management.base import BaseCommand
from cards.models import Card
from cards.utils import prepare_message, send_message


class Command(BaseCommand):
    help = "Send messages to filtered cards"

    def add_arguments(self, parser):
        parser.add_argument('--status', type=str)

    def handle(self, *args, **kwargs):

        queryset = Card.objects.all()

        if kwargs['status']:
            queryset = queryset.filter(status=kwargs['status'])

        for card in queryset:
            message = prepare_message(card.card_number, card.balance)
            send_message(message)

        self.stdout.write(self.style.SUCCESS("Messages sent successfully"))
