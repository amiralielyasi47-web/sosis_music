from django.contrib import admin
from django.urls import path
from .models import *
admin.site.register(musics)
urlpatterns = [path('admin/', admin.site.urls)]