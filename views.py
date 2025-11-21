from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.contrib import messages
from django.conf import settings
from .models import Enquiry
import qrcode
from django.http import HttpResponse


def generate_qr(request):
    form_url = "http://127.0.0.1:8000/"   # yahan apna form ka URL daale

    qr = qrcode.make(form_url)

    response = HttpResponse(content_type="image/png")
    qr.save(response, "PNG")
    return response



def enquiry_form(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        course = request.POST.get('course')
        qualification = request.POST.get('qualification')
        message_text = request.POST.get('message')

        # Save data in database
        Enquiry.objects.create(
            name=name,
            email=email,
            phone=phone,
            course=course,
            qualification=qualification,
            message=message_text
        )

        # ---------------------------
        # Admin Notification Email
        # ---------------------------
        admin_subject = "New Enquiry Received"
        admin_message = f"""
New enquiry received:

Name: {name}
Email: {email}
Phone: {phone}
Course: {course}
Qualification: {qualification}

Message:
{message_text}
"""

        send_mail(
            subject=admin_subject,
            message=admin_message,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=["altafmansoori04@gmail.com"],
            fail_silently=False,
        )

        # ---------------------------
        # User Confirmation Email
        # ---------------------------
        user_subject = "Thank you for your enquiry!"
        user_message = f"""
Hello {name},

Thank you for contacting us. 
We have received your enquiry and will get back to you soon.

Regards,
LearnMore Technology
"""

        send_mail(
            subject=user_subject,
            message=user_message,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[email],
            fail_silently=False,
        )

        # Success message on UI
        messages.success(request, "Your enquiry has been submitted successfully!")
        return redirect("enquiry_form")

    return render(request, "form.html")
