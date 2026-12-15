from django.shortcuts import render, get_object_or_404 ,redirect
from .models import  musics
from django.contrib.auth.decorators import login_required
from django.contrib import messages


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
    if request.method == "POST":
        form = musicsForm(request.POST, request.FILES)

        if form.is_valid():
            music = form.save()
            print("MUSIC SAVED:", music.id)
            return redirect("/")
    else:
        form = musicsForm()

    return render(request, "form_music.html", {"forms": form})
@login_required(login_url="/account/login")
def delete(request,id):
    music=get_object_or_404(musics,id=id)
    if request.method=="POST":
        music.delete()
        return redirect("/")
    return render (request,"delete.html",{"music": music})
@login_required(login_url="/account/login")
def edit(request,id):
    music=get_object_or_404(musics,id=id)
    if request.method=="POST":
        form = musicsForm(request.POST, request.FILES,instance=music)
        if form.is_valid():
            form.save()
            return redirect("/")
    else:
       form=musicsForm(instance=music)
    return render(request , "edit_sosis.html",{"form":form,"music":music})

 
