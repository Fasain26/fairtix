from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from .models import Event, TicketTier


class EventModelTests(TestCase):
    def test_str_returns_event_name(self):
        event = Event.objects.create(
            name="Fairtix Fest", venue="GBK Jakarta", starts_at=timezone.now()
        )
        self.assertEqual(str(event), "Fairtix Fest")

    def test_events_are_ordered_by_start_time(self):
        later = Event.objects.create(
            name="Later",
            venue="A",
            starts_at=timezone.now() + timedelta(days=2),
        )
        sooner = Event.objects.create(
            name="Sooner",
            venue="B",
            starts_at=timezone.now() + timedelta(days=1),
        )
        self.assertEqual(list(Event.objects.all()), [sooner, later])


class TicketTierModelTests(TestCase):
    def setUp(self):
        self.event = Event.objects.create(
            name="Fairtix Fest", venue="GBK Jakarta", starts_at=timezone.now()
        )

    def test_default_max_per_buyer_is_four(self):
        tier = TicketTier.objects.create(
            event=self.event, name="Regular", price=150000, quantity=100
        )
        self.assertEqual(tier.max_per_buyer, 4)

    def test_str_shows_event_and_tier_name(self):
        tier = TicketTier.objects.create(
            event=self.event, name="VIP", price=500000, quantity=20
        )
        self.assertEqual(str(tier), "Fairtix Fest - VIP")

    def test_deleting_event_deletes_its_tiers(self):
        TicketTier.objects.create(
            event=self.event, name="Regular", price=150000, quantity=100
        )
        self.event.delete()
        self.assertEqual(TicketTier.objects.count(), 0)