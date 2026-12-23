from django.shortcuts import render, get_object_or_404 ,redirect
from .models import  musics
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test



from .forms import musicsForm
def play_list_h(request):
    music = musics.objects.all().order_by('file')
    q = request.GET.get('q', '').strip()
    if q:
        music = music.filter(music_name__icontains=q)
    return render(request, 'home.html', {'musics': music})
def about_us(request):
    return render(request, 'about_us.html')
def detail(request, id):
    music = get_object_or_404(musics, id=id)
    return render(request, 'detail.html', {'music': music})
@login_required(login_url="/account/login")
def created(request):

    if request.method == 'POST':

        form = musicsForm(request.POST, request.FILES)

        print("========== UPLOAD DEBUG ==========")
        print("POST:", request.POST)
        print("FILES:", request.FILES)
        print("IS VALID:", form.is_valid())
        print("FORM ERRORS:", form.errors)

        if form.is_valid():

            try:
                music = form.save()

                print("SUCCESS:", music.id)

                return redirect('/')

            except Exception as e:
                print("SAVE ERROR:", repr(e))

    else:
        form = musicsForm()

    return render(request, 'form_music.html', {'forms': form})
@login_required(login_url="/account/login")
def delete(request,id):
    music=get_object_or_404(musics,id=id)
    if request.method=="POST":
        music.delete()
        return redirect("sosis")
    return render (request,"delete.html",{"music": music})
@login_required(login_url="/account/login")
def edit(request,id):
    music=get_object_or_404(musics,id=id)
    if request.method=="POST":
        form = musicsForm(request.POST, request.FILES,instance=music)
        if form.is_valid():
            form.save()
            return redirect("sosis")
    else:
       form=musicsForm(instance=music)
    return render(request , "edit.html",{"form":form,"music":music})
def is_superuser(user):
    return user.is_superuser
@login_required
@user_passes_test(is_superuser,login_url="/account/403_error/",redirect_field_name=None)
@user_passes_test(lambda user: user.is_superuser)
def music_mangement(request):
    music = musics.objects.all()
    
    return render(request,"music_management.html",{'music':music})

def error_403(request):
    return render(request,"403_error.html",status=403)


def error_403(request):
    return render(request,"403_error.html",status=403)

 
