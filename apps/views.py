from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.template import loader
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login,logout

# Create your views here.
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save() 
            login(request,user)
            return redirect('lgn')
    else: 
        initial_data={'username':'','password1':'','password2':''}
        form = UserCreationForm(initial=initial_data)
    return render(request, 'auth/signup.html', {'form':form})

def lgn(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect('home')
    else:
        initial_data={'username':'','password':''}
        form = AuthenticationForm(initial=initial_data)
    return render(request, 'auth/login.html', {'form':form})
    
def lgt(request):
    pass
def home(request):
    return render(request,'index.html')
