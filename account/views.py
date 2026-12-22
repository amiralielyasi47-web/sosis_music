from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.utils.http import url_has_allowed_host_and_scheme
from django.contrib import messages
from .forms import MyUserCreation
from home.views import musics
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash


def sign_up(request):
    if request.method == 'POST':
        form =MyUserCreation(request.POST)
        if form.is_valid():
            form.save()
            user = authenticate(request,username=form.cleaned_data["username"],password=form.cleaned_data["password1"])
            if user:
                messages.add_message(request,messages.SUCCESS,"Your account has been successfully created.")
                login(request, user)
            return redirect('/')
    else:
        form=MyUserCreation()
    return render(request, 'sign-up.html', {'form': form})
def login_(request):
    next=request.GET.get('next') or request.POST.get('next')
    print(next)
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username=username, password=password)
        if user is not None:
            login(request, user)
            messages.add_message(request, messages.SUCCESS, f"welcom back {username}")

            if next and url_has_allowed_host_and_scheme(next,allowed_hosts=["127.0.0.1:8000"]):
              return redirect(next)
            return redirect("/")
        else:
            return render(request, 'login.html', {'error': 'Username or password is incorrect'})
    return render(request,'login.html',{'next': next})
@login_required(login_url="/account/login")
def logout_(request):
    logout(request)
    messages.add_message(request, messages.ERROR,"your account loged out")

    return redirect('/')
@login_required
def change_pass(request):
    form=PasswordChangeForm(user=request.user,data=request.POST)
    if form.is_valid():
        form.save()
        messages.success(request,"Your password changed")
        update_session_auth_hash(request,request.user)
        return redirect("/")
    else:
        form=PasswordChangeForm(user=request.user)
    return render(request,"change_pass.html",{"form": form})
@login_required(login_url="/account/login")
def prof_view(request):

  return render(request,"profile.html")

