from celery import shared_task
from django.core.mail import send_mail

@shared_task
def SendMail(email,name):
    print(f"Sent reminder email to {email}")
    send_mail(
        subject=f"Birthday Wishes to {name} !!!",
        message="BirthDay Wishes from Vijay",
        from_email='connectly.now@gmail.com',
        recipient_list=[email],
    )

@shared_task
def ping():
    print("PING task executed")
    return "pong"
