from django.db.models import Exists, OuterRef, Value, BooleanField
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .forms import NewForm, CategoryForm, CommentForm
from .models import Category, New, Comment, NewLike
from django.http import HttpRequest, HttpResponse


def home(request):
    categories = Category.objects.all()
    if request.user.is_authenticated:
        if request.GET.get('q'):
            news = New.objects.filter(
                newlike__user=request.user
            ).annotate(
                is_like=Value(True, output_field=BooleanField())
            )
        else:
            news = New.objects.annotate(
                is_like=Exists(
                    NewLike.objects.filter(
                        user=request.user,
                        new=OuterRef('pk')
                    )
                )
            )
    else:
        news = New.objects.all()
    context = {
        'categories': categories,
        'news': news,
        'title': 'News world'
    }
    return render(request, 'main/index.html', context)


def new_detail(request, new_id):
    new = New.objects.get(id=new_id)
    new.views_count += 1
    new.save()
    categories = Category.objects.all()
    comments = new.comments.order_by('-created')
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


@login_required(login_url='home')
def save_comment(request, new_id):
    new = New.objects.get(id=new_id)
    if request.method == 'POST':
        form = CommentForm(data=request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.new = new
            comment.user = request.user
            comment.save()
    return redirect('detail', new_id=new.pk)


@login_required(login_url='home')
def update_comment(request, new_id, comment_id):
    comment = Comment.objects.get(id=comment_id, new_id=new_id)
    context = {}
    if request.user == comment.user:
        if request.method == 'POST':
            form = CommentForm(data=request.POST, instance=comment)
            if form.is_valid():
                form.save()
                return redirect('detail', new_id=new_id)
        context['form'] = CommentForm(instance=comment)
        context['comment'] = comment
    return render(request, 'main/update_comment.html', context)


@login_required(login_url='home')
def delete_comment(request, comment_id):
    comment = Comment.objects.get(pk=comment_id)
    if comment.user == request.user or request.user.is_superuser:
        if request.method == 'POST':
            new_id = comment.new.pk
            comment.delete()
            return redirect('detail', new_id=new_id)
        return render(request, 'main/confirm_delete_comment.html', {'comment': comment})
    return redirect('home')


@login_required(login_url='home')
def add_like_for_new(request, new_id):
    new_like, created = NewLike.objects.get_or_create(new_id=new_id, user=request.user)
    if not created:
        new_like.delete()
    return redirect(request.META.get('HTTP_REFERER', 'home'))