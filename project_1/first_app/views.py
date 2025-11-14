from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def courses():
    return HttpResponse("this is course page")

def about():
    return HttpResponse("this is about page")