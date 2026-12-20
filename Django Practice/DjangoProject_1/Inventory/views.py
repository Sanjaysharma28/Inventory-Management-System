from django.shortcuts import render

def WelcomePage(request):
    Context = {
        "name" : "Sanjay Sharma R",
        "role" : "admin",
        "numbers" : [1,2,3,4,5] ,
        "marks" : {
            "Tamil" : 90,
            "English" : 95,
            "Maths" : 85,
            "Computer Science" : 90,
            
            
        }
    }
    return render(request,'index.html',Context)