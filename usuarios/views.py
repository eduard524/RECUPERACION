
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def login_view(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request, username=username, password=password)
        if user:
            login(request,user)
            return redirect('usuarios')
        else:
            return render(request,'auth/login.html',{'error':'Credenciales incorrectas'})
    return render(request,'auth/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def usuarios_listar(request):
    return render(request,'usuarios/listar.html',{'usuarios':User.objects.all()})

@login_required
def usuarios_crear(request):
    if request.method=='POST':
        User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )
        return redirect('usuarios')
    return render(request,'usuarios/crear.html')

@login_required
def usuarios_eliminar(request,id):
    u=get_object_or_404(User,id=id)
    u.delete()
    return redirect('usuarios')

@login_required
def creditos(request):
    return render(request,'creditos.html')
