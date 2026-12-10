from django.conf import settings
from django.db import models


class AICreditTransaction(models.Model):
    DAILY_RESET = "daily_reset"
    AI_USAGE = "ai_usage"
    AI_REFUND = "ai_refund"
    OWNER_TOPUP = "owner_topup"

    TYPE_CHOICES = [
        (DAILY_RESET, "Daily reset"),
        (AI_USAGE, "AI usage"),
        (AI_REFUND, "AI refund"),
        (OWNER_TOPUP, "Owner top-up"),
    ]

    wallet = models.ForeignKey(
        "chat.AIWallet",
        on_delete=models.CASCADE,
        related_name="transactions",
    )
    transaction_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    free_delta = models.IntegerField(default=0)
    purchased_delta = models.IntegerField(default=0)
    reason = models.CharField(max_length=255, blank=True)
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="ai_credit_actions",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "ai_credit_transactions"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.transaction_type}: wallet {self.wallet_id}"
