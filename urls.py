from django.urls import path
from .views import enquiry_form
from .views import generate_qr


urlpatterns = [
    path('', enquiry_form, name='enquiry_form'),
    path("qr/", generate_qr, name="qr"),

    
]
