"""
URL configuration for mydjangoproject project.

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
from django.urls import path,include
from home.views import (example_api, department_api, employee_api, skills_api, create_employee_api)

urlpatterns = [
    path('example/', example_api, name='example_api'),
    path('department/', department_api, name="department_api"),
    path('employee/', employee_api, name="employee_api"),
    path('skills/', skills_api, name="skills_api"),
    path('create-employee/', create_employee_api, name="create_employee_api")
]