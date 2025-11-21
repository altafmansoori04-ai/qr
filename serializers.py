from rest_framework import serializers
from .models import Enquiry

class EnquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = Enquiry
        fields = ['id', 'first_name', 'last_name', 'email', 'phone', 
                  'course', 'qualification', 'message', 'created_at']
        read_only_fields = ['id', 'created_at']


