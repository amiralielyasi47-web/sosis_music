from django.urls import path
from .views import *

urlpatterns = [    
               path('login/',login_,name='login'),  
               path("sign-up/", sign_up, name="sign-up"),
               path("logout/",logout_,name="logout"),

]