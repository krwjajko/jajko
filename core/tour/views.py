from django.shortcuts import (render,
                              redirect,
                              get_object_or_404)
from .models import Category, Photo
from .forms import PhotоForm, Photo

from django.contrib.auth import authenticate, login

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')  # или куда надо после входа
        else:
            return render(request, 'login.html', {'error': 'Неверный логин или пароль'})
    return render(request, 'tour/login.html')



def index(request):
    category = Category.objects.all()
    return render(request,
                  'tour/index.html',
                  {"category": category})


def category_list(request):
    category = Category.objects.all()
    return render(request,
                  'tour/categories.html',
                  {"category": category})


def category_gallery(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    photos = Photo.objects.filter(category=category)
    form = PhotоForm()
    return render(request,
                  'tour/contest-details.html',
                  {'category': category,
                   'photos': photos,
                   'form': form
                   })


def add_photo_to_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    if request.method == 'POST':
        form = PhotоForm(request.POST, request.FILES)
        if form.is_valid():
            new_photo = form.save(commit=False)
            new_photo.category = category
            new_photo.save()

    return redirect('category_gallery',
                    category_id=category_id)







