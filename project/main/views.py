from django.shortcuts import render, redirect

from .forms import NewForm, CategoryForm, CommentForm
from .models import Category, New
from django.http import HttpRequest, HttpResponse

# Create your views here.

def home(request):
    categories=Category.objects.all()
    news=New.objects.all()
    context={
        'categories':categories,
        'news':news,
        'title':'News world'
    }
    return render(request, 'main/index.html', context)


def new_detail(request, new_id):
    new = New.objects.get(id=new_id)
    new.views_count += 1
    new.save()
    categories = Category.objects.all()
    comments = new.comments.all()
    form = CommentForm()

    context = {
        'new': new,
        'categories': categories,
        'comments': comments,
        'form': form
    }
    return render(request, 'main/detail.html', context)

def new_by_category(request, category_id):
    categories=Category.objects.all()
    news=New.objects.filter(category_id=category_id)
    context = {
        'news': news,
        'categories': categories
    }
    return render(request, 'main/index.html', context)

def add_news(request: HttpRequest):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = NewForm(data=request.POST, files=request.FILES)
            if form.is_valid():
                new = form.save()
                return redirect('detail', new_id=new.pk)
        else:
            form = NewForm()
        context = {
            'form': form
        }
        return render(request, 'main/add_news.html', context)
    else:
        return redirect('home')

def update_new(request, new_id: int):
    new = New.objects.get(id=new_id)
    if request.method == 'POST':
        form = NewForm(data=request.POST, files=request.FILES, instance=new)
        if form.is_valid():
            form.save()
            return redirect('detail', new_id=new.id)
    else:
        form = NewForm(instance=new)
    context = {
        'form': form
    }
    return render(request, 'main/add_news.html', context)


def delete_new(request, new_id):
    new = New.objects.get(id=new_id)
    if request.method == 'POST':
        new.delete()
        return redirect('home')

    context = {
        'new': new
    }
    return render(request, 'main/confirm_delete.html', context)


def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoryForm()
    context = {
        'form': form
    }
    return render(request, 'main/add_category.html', context)


def update_category(request, category_id):
    category = Category.objects.get(id=category_id)
    if request.method == 'POST':
        form = CategoryForm(data=request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoryForm(instance=category)
    context = {
        'form': form,
        'category': category
    }
    return render(request, 'main/add_category.html', context)


def delete_category(request, category_id):
    category = Category.objects.get(id=category_id)
    if request.method == 'POST':
        category.delete()
        return redirect('home')
    context = {
        'category': category
    }
    return render(request, 'main/confirm_delete_category.html', context)