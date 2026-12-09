from django.shortcuts import render,get_object_or_404

from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework import authentication,permissions

from review_management.serializers import ReviewSerializer
from review_management.models import Review

from course_management.models import Course


# Create your views here.

class ReviewListCreateView(ListCreateAPIView):

  authentication_classes=[authentication.TokenAuthentication]
  
  permission_classes=[permissions.IsAuthenticated]

  serializer_class=ReviewSerializer

  def get_queryset(self):

    return Review.objects.filter(student=self.request.user)
  
  def perform_create(self,serializer):

    course_id=self.kwargs.get("pk")

    course_obj=get_object_or_404(Course,id=course_id)

    serializer.save(course=course_obj,student=self.request.user)
  
class ReviewRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

  serializer_class=ReviewSerializer

  queryset=Review.objects.all()

  authentication_classes=[authentication.TokenAuthentication]

  permission_classes=[permissions.IsAuthenticated]




  

