from rest_framework import serializers

from enrollment_management.models import Enrollment

class EnrollmentSerializer(serializers.ModelSerializer):

  class Meta:
    model=Enrollment
    fields="__all__"
    read_only_fields=[fields]