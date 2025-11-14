from django.shortcuts import render 
# C:\Django\project_2\templates
def index(request):
    return render(request,'first_app/index.html')