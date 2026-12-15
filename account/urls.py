from django.urls import path
from .views import login_,sign_up,logout_,change_pass

urlpatterns = [    
               path('login/',login_,name='login'),  
               path("sign-up/", sign_up, name="sign-up"),
               path("logout/",logout_,name="logout"),
               path("change_password/",change_pass,name="change_password"),


]
