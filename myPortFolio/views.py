# myPortFolio/views.py

from django.shortcuts import render

def index(request):
    return render(request, 'myPortFolio/index.html')
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import render, redirect
from django.contrib import messages

def send_message(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        # Full message
        email_message = f"""
        You have a new message from your portfolio contact form:

        Name: {name}
        Email: {email}
        Subject: {subject}
        
        Message:
        {message}
        """

        # Send email
        send_mail(
            subject=f"Portfolio Contact Form: {subject}",
            message=email_message,
            from_email=settings.EMAIL_HOST_USER,  # your Gmail
            recipient_list=[settings.EMAIL_HOST_USER],  # receive on your Gmail
            fail_silently=False,
        )

        messages.success(request, "Your message has been sent successfully!")
        return redirect('home')  # redirect to contact page
    return render(request, "index.html")

