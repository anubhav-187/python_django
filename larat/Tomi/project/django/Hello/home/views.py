from django.shortcuts import render,HttpResponse

# Create your views here.
def index(request):
    context = {
        "variable1":"Harry is great",
        "variable2":"Rohan is great"
    }
    return render(request,'index.html',context)
    # return HttpResponse("this is homepage")
def about(request):
    return render(request,'about.html') # pyright: ignore[reportUndefinedVariable]
    # return HttpResponse("this is about page")
def services(request):
    return render(request,'services.html') # pyright: ignore[reportUndefinedVariable]
    # return HttpResponse("this is services page")
def contact(services):
    return render(request,'contact.html') # pyright: ignore[reportUndefinedVariable]
    # return HttpResponse("this is contact page")

