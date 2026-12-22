from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import forms
from .views import *
urlpatterns = [
    path('',play_list_h,name='play_list'),  
    path('about-us/',about_us, name='about_us'),
    path('siman/',created, name='siman'),
    path('detail/<int:id>/',detail, name='detail'),
    path('delete/<int:id>/',delete, name='delete'),
    path('edit/<int:id>/',edit, name='edit'),
    path("sosis/",music_mangement,name="sosis"),

    path("403_error/",error_403,name="403-error"),



] + static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
