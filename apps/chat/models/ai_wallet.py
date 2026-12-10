from django.conf import settings
from django.db import models


class AIWallet(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="ai_wallet",
    )
    free_credits = models.PositiveIntegerField(default=10)
    purchased_credits = models.PositiveIntegerField(default=0)
    last_daily_reset = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def total_credits(self):
        return self.free_credits + self.purchased_credits

    class Meta:
        db_table = "ai_wallets"

    def __str__(self):
        return f"AI wallet: {self.user_id}"
