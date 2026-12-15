from django.db import models


class Event(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    venue = models.CharField(max_length=200)
    starts_at = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["starts_at"]

    def __str__(self):
        return self.name


class TicketTier(models.Model):
    event = models.ForeignKey(
        Event, on_delete=models.CASCADE, related_name="tiers"
    )
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    quantity = models.PositiveIntegerField()
    max_per_buyer = models.PositiveSmallIntegerField(default=4)

    def __str__(self):
        return f"{self.event.name} - {self.name}"