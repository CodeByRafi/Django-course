from django.http import HttpResponse

def home(request):
    return HttpResponse("Fucking page")

def contact(request):
    return HttpResponse("contact page")