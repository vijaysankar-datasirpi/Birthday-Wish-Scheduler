from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Reminder
from .tasks import SendMail

@receiver(post_save, sender=Reminder)
def schedule_reminder_task(sender, instance, created, **kwargs):
    if created:
        print(f"{instance.email}:{instance.user.name}")
        SendMail.apply_async(
            args=[instance.email,instance.user.name],
            eta=instance.remind_at
        )