from django.shortcuts import render

# Create your views here.
def home(request):
    d = {'author':'rafi', 'age': 23, 'list': [1,2,3,4]}
    return render(request,'home.html',d)