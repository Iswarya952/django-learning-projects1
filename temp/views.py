from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def match(request):
    return render(request,"temp/temp.html")
def temp(request):
    return render(request, 'temp/temp.html')