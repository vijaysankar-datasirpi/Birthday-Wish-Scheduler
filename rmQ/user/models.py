from django.db import models

class user(models.Model):
    name=models.CharField(max_length=20)
    email = models.EmailField()


    class Meta:
        db_table='user'


class Reminder(models.Model):
    user = models.ForeignKey(user, on_delete=models.CASCADE)
    email = models.EmailField()
    remind_at = models.DateTimeField()
    REPEAT_CHOICES = [
        ('none', 'Do not repeat'),
        ('yearly', 'Repeat every year'),
    ]
    repeat = models.CharField(max_length=10, choices=REPEAT_CHOICES, default='none')
    sent = models.BooleanField(default=False)
    def __str__(self):
        return f"Reminder for {self.email} at {self.remind_at}"
