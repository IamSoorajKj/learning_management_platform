"""
URL configuration for lms_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from accounts.views import TrainerSignUpView
from accounts.views import TrainerProfileRetrieveUpdateView,StudentSignUpView,StudentProfileRetrieveUpdateView

from course_management.views import CourseListCreateView
from course_management.views import CourseRetrieveUpdateDeleteView

from module_management.views import ModuleCreateView,ModuleRetrieveUpdateDeleteView

from lesson_management.views import LessonCreateView,LessonRetrieveUpdateDeleteView

from review_management.views import ReviewListCreateView,ReviewRetrieveUpdateDeleteView

from rest_framework.authtoken.views import ObtainAuthToken

from task_management.views import TaskListCreateView,TaskRetrieveUpdateView


from enrollment_management.views import EnrollmentListView,EnrollmentCreateView

urlpatterns = [
    path('admin/', admin.site.urls),

    #accounts

    path('trainer/signup/',TrainerSignUpView.as_view()),
    
    path('token/',ObtainAuthToken.as_view()),

    #profile

    path('trainer/profile/',TrainerProfileRetrieveUpdateView.as_view()),

    #course

    path('trainer/courses/',CourseListCreateView.as_view()),
    
    path('trainer/course/<int:pk>/',CourseRetrieveUpdateDeleteView.as_view()),

    #module

    path('trainer/course/<int:pk>/module/',ModuleCreateView.as_view()),

    path('module/<int:pk>/',ModuleRetrieveUpdateDeleteView.as_view()),

    #lesson

    path('module/<int:pk>/lesson/',LessonCreateView.as_view()),
    
    path('lesson/<int:pk>/',LessonRetrieveUpdateDeleteView.as_view()),

    #student

    path('student/signup/',StudentSignUpView.as_view()),
    path('student/profile/',StudentProfileRetrieveUpdateView.as_view()),

    #enrollment list

    path('enrollments/',EnrollmentListView.as_view()),

    #enrollment create

    path('course/<int:pk>/enroll/',EnrollmentCreateView.as_view()),

    #review
    path('course/<int:pk>/review/',ReviewListCreateView.as_view()),
    path('review/<int:pk>/',ReviewRetrieveUpdateDeleteView.as_view()),

    #task

    path('modules/<int:pk>/tasks/',TaskListCreateView.as_view()),
    path('modules/<int:module_id>/tasks/<int:pk>/',TaskRetrieveUpdateView.as_view()),

]
