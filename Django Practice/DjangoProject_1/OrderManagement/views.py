from django.shortcuts import render

def WelcomePage(request):
    return render(request,'index.html')