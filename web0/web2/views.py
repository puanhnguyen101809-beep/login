from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm, CustomAuthenticationForm

def home(request):
    return render (request, "home.html")

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        else:
            # Nếu form không hợp lệ (ví dụ: username đã tồn tại), truyền lỗi ra template
            return render(request, 'register.html', {'form': form, 'form_errors': form.errors})
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})

def custom_login(request):
    if request.method == 'POST':
        form1 = CustomAuthenticationForm(data=request.POST)
        if form1.is_valid():
            from django.contrib.auth import login
            user = form1.get_user()
            login(request, user)
            return redirect('home')
        else:
            # Form không hợp lệ - hiển thị lỗi
            return render(request, 'login.html', {'form': form1})
    else:
        form1 = CustomAuthenticationForm()
    return render(request, 'login.html', {'form': form1})

def Mamnon(request):
    return render (request, "Mamnon.html")
def Thcs(request):
    return render (request, "Thcs.html")
def Thpt(request):
    return render (request, "Thpt.html")
def Tieuhoc(request):
    return render (request, "Tieuhoc.html")






# Create your views here.
