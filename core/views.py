from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def hola(request):
    print("Hola Mundo desde la consola")

    return HttpResponse("<h1>Hola Mundo desde html Django</h1>")