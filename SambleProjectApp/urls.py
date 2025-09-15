"""
URL configuration for SambleProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.urls import path

from SambleProjectApp.views import *




urlpatterns = [
    path('task',task.as_view(),name='task' ),
    path('table',Table.as_view(),name='table'),
    path('login', login.as_view(),name='login'),
    path('login2',login2.as_view(),name='login2'),
    path('login3',login3.as_view(),name='login3'),
    path('login4',login4.as_view(),name='login4'),
    path('login5',login5.as_view(),name='login5'),
    path('timetable',timetable.as_view(),name='timetable'),
    path('page',page.as_view(),name='page'),
    path('webpage',webpage.as_view(),name='webpage'),
    path('zindex',zindex.as_view(),name='zindex'),
    path('form',form.as_view(),name='form'),
    path('employee',form.as_view(),name='employee'),
    path('staff',employee.as_view(),name='employee'),






    
    
   
]

