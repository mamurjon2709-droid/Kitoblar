from django.db import models




class Muallif(models.Model):
    nomi = models.CharField(max_length=100)
    def __str__(self):
        return self.nomi

class Janr(models.Model):
    nomi = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.nomi

class Kitob(models.Model):
    nomi = models.CharField(max_length=200)
    muallif = models.ForeignKey('Muallif', on_delete=models.CASCADE)
    janrlar = models.ManyToManyField('Janr')
    til = models.CharField(max_length=50)
    narx = models.DecimalField(max_digits=10, decimal_places=2)
    mavjud = models.BooleanField(default=True)
    qoshilgan_sana = models.DateTimeField(auto_now_add=True)


class KitobNusxa(models.Model):
    kitob = models.ForeignKey('Kitob', on_delete=models.CASCADE)
    inverter_raqami = models.CharField(max_length=50)
    holati = models.CharField(max_length=50)
    nusxa = models.ForeignKey

class Ijara(models.Model):
    nusxa = models.ForeignKey
    oluchi = models.CharField(max_length=100)
    olingan_sana = models.DateField

    def __str__(self):
        return self.oluchi
    