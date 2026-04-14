"""
URL configuration for calculator project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from operations.views import AdditionView
from operations.views import SubtractionView
from operations.views import MultiplicationView
from operations.views import DivisionView
from operations.views import FloorDivisionView
from operations.views import CubeView
from operations.views import OddEvenView


urlpatterns = [
    path('admin/', admin.site.urls),
    path("api/addition/",AdditionView.as_view()),
    path("api/subtraction/",SubtractionView.as_view()),
    path("api/multiplication/",MultiplicationView.as_view()),
    path("api/division/",DivisionView.as_view()),
    path("api/floordivision/",FloorDivisionView.as_view()),
    path("api/cube/",CubeView.as_view()),
    path("api/oddeven/",OddEvenView.as_view()),
    


]
