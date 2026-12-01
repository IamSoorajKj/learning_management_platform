from django.shortcuts import render,get_object_or_404

from enrollment_management.models import Enrollment
from enrollment_management.serializers import EnrollmentSerializer

from rest_framework.generics import ListAPIView,CreateAPIView

from course_management.models import Course

from rest_framework import authentication,permissions

# Create your views here.

class EnrollmentListView(ListAPIView):

  authentication_classes=[authentication.TokenAuthentication]

  permission_classes=[permissions.IsAuthenticated]

  serializer_class=EnrollmentSerializer

  def get_queryset(self):

    return Enrollment.objects.filter(student=self.request.user)

class EnrollmentCreateView(CreateAPIView):

  authentication_classes=[authentication.TokenAuthentication]

  permission_classes=[permissions.IsAuthenticated]

  serializer_class=EnrollmentSerializer

  def perform_create(self,serializer):

    course_id=self.kwargs.get("pk")

    course_obj=get_object_or_404(Course,id=course_id)

    serializer.save(course=course_obj,student=self.request.user)