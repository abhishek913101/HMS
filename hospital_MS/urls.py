"""hospital_MS URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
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
from app1.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',index_view),
    path('home/',homepage),
    path('addp/',addpatient),
    path('listp/',listpatient),
    path('edit/<id>/',editpatient),
    path('delete/<id>/',deletepatient),
    path('addd/',adddoctor),
    path('listd/',listdoctor),
    path('editd/<id>/',editdoctor),
    path('deleted/<id>/',deletedoctor),
    path('addap/',addaptm),
    path('lista/',lista),
    path('register/',registration_view),
    path('login/',login_view),
    path('logout/',logout_view),
]
