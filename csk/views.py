from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('<h1> ms dhoni is a caption of csk</h1>')
def vicecaptain(request):
    return HttpResponse('<h1>sanjuu is a vicecaptain of csk</h1>')