from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.forms import SetPasswordForm
import logging

logger = logging.getLogger(__name__)

@receiver(post_save, sender=User)
def log_password_change(sender, instance, **kwargs):
    if instance.last_login and instance.password:
        logger.info(f"Password reset for user: {instance.username} at {instance.last_login}")