from django.shortcuts import render
def base_view(request):
    return render(request, 'base.html')

def login_view(request):
    return render(request, 'login.html')

def loginJefe(request):
    return render(request, 'loginJefe.html')

def loginBodeguero(request):
    return render(request, 'loginBodeguero.html')
