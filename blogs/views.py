from gc import get_objects
from .forms import CreateBlog,UpdateBlogForm,CreateAreaBlog ,CreateCity,UpdateCityForm
from .models import Blog,Area,City
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse

# Create your views here.
def index(request):
    blogs = Blog.objects.all()
    context = {
        "blogs":blogs
    }
    return render(request, "index.html", context)


def create_blog(request):
    if request.method == "POST":
        form = CreateBlog(request.POST, request.FILES)
        if form.is_valid():
            form.save()  # сохраняем новый пост в БД
            return redirect("/#")  # после сохранения — переход на главную страницу
    else:
        form = CreateBlog()

    context = {
        "form": form
    }
    return render(request, "main.html", context)

def update_blog(request, id):
    blog = get_object_or_404(Blog, pk=id)

    if request.method == 'POST':
        form = UpdateBlogForm(request.POST, instance=blog)
        if form.is_valid():
            form.save()
            return redirect("http://127.0.0.1:8000/")
    else:
        form = UpdateBlogForm(instance=blog)

    context = {"update_form": form}
    return render(request, "update_form_blog.html", context)


def delete_blog(request, id):
    try:
        blog = Blog.objects.get(pk=id)
        blog.delete()

    except:
        return HttpResponse("не найдено")
    return redirect("http://127.0.0.1:8000/")


def about_blog(request):
    return render(request, "about.html")

def area_blog(request):
    areas = Area.objects.all()
    context = {
        "areas": areas
    }
    return  render(request,"area.html",context)


def delete_area(request, id):
    try:
        area = Area.objects.get(pk=id)
        area.delete()

    except:
        return HttpResponse("не найдено")
    return redirect("http://127.0.0.1:8000/area/")

def update_area(request, id):
    area = get_object_or_404(Blog, pk=id)

    if request.method == 'POST':
        form = UpdateBlogForm(request.POST, instance=area)
        if form.is_valid():
            form.save()
            return redirect("http://127.0.0.1:8000/area/")
    else:
        form = UpdateBlogForm(instance=area)

    context = {"update_area": update_area}
    return render(request, "updete_area.html", context)


def create_area(request):
    if request.method == "POST":
        form = CreateAreaBlog(request.POST, request.FILES)
        if form.is_valid():
            form.save()  # сохраняем новый пост в БД
            return redirect("http://127.0.0.1:8000/area/")  # после сохранения — переход на главную страницу
    else:
        form = CreateAreaBlog()

    context = {
        "form": form
    }
    return render(request, "create_area.html", context)



def city_blog(request):
    city = City.objects.all()
    context = {
        "cites": city
    }
    return render(request,"city.html",context)


def create_city(request):
    if request.method == 'POST':
        city_form = CreateCity(request.POST)
        if city_form.is_valid():
            city_form.save()
            # После успешного сохранения — возвращаемся на главную
            return redirect('http://127.0.0.1:8000/city/')  # имя URL для главной страницы
    else:
        city_form = CreateCity()

    context = {
        "city_form": city_form
    }
    return render(request, "create_city.html", context)



def city_update_blog(request,id):
    city = get_object_or_404(City,pk=id)


    if request.method =='POST':
        city_form = UpdateCityForm(request.POST,instance=city)
        if city_form.is_valid():
            city_form.save()
            return redirect("http://127.0.0.1:8000/city/")

    else:
        city_form = UpdateCityForm(instance=city)



    context = {"city_form": city_form}
    return render (request, "update.html",context)


def city_delete_blog(request, id):
    try:
        city = City.objects.get(pk=id)
        city.delete()
    except:
        return HttpResponse("не найдено")
    return redirect ('http://127.0.0.1:8000/city/')