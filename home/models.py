from django.db import models
from django.utils import timezone
class musics (models.Model):

    music_name=models.CharField(verbose_name="musics name",max_length=100,default='')
    artist = models.CharField(verbose_name='singer', max_length=200)
    file = models.FileField(verbose_name='music_file', upload_to='media/musics')
    image= models.ImageField(verbose_name="images",upload_to="media/pictors")
    text= models.TextField(verbose_name="text" ,max_length=10000,default='')
    date = models.DateTimeField(default=timezone.now)    
    def __str__(self):
  
        return f"{self.artist} - {self.music_name}"

 

        

 
          
