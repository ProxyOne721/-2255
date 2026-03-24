#coding:utf-8
from django.shortcuts import render, redirect
from django.http import Http404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from models import Article

def archive(request):
    return render(request, 'archive.html', {"posts": Article.objects.all()})

def get_article(request, article_id):
    try:
        post = Article.objects.get(id=article_id)
        return render(request, 'article.html', {"post": post})
    except Article.DoesNotExist:
        raise Http404

def create_post(request):
    if not request.user.is_authenticated():
        raise Http404
    
    if request.method == "POST":
        form = {
            'title': request.POST.get("title", "").strip(),
            'text': request.POST.get("text", "").strip(),
        }
        
        errors = []
        
        if not form["title"]:
            errors.append(u"Название статьи не может быть пустым")
        if not form["text"]:
            errors.append(u"Текст статьи не может быть пустым")
        
        if form["title"] and Article.objects.filter(title=form["title"]).exists():
            errors.append(u"Статья с таким названием уже существует")
        
        if not errors:
            article = Article.objects.create(
                title=form["title"],
                text=form["text"],
                author=request.user
            )
            return redirect('get_article', article_id=article.id)
        else:
            return render(request, 'create_post.html', {
                'form': form,
                'errors': errors
            })
    else:
        return render(request, 'create_post.html', {})

def register(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        password2 = request.POST.get("password2", "")
        
        errors = []
        
        # Проверка на заполненность полей
        if not username:
            errors.append(u"Имя пользователя не может быть пустым")
        if not email:
            errors.append(u"Email не может быть пустым")
        if not password:
            errors.append(u"Пароль не может быть пустым")
        if not password2:
            errors.append(u"Подтверждение пароля не может быть пустым")
        
        # Проверка совпадения паролей
        if password and password2 and password != password2:
            errors.append(u"Пароли не совпадают")
        
        # Проверка на уникальность имени пользователя
        if username and User.objects.filter(username=username).exists():
            errors.append(u"Пользователь с таким именем уже существует")
        
        # Проверка на уникальность email
        if email and User.objects.filter(email=email).exists():
            errors.append(u"Пользователь с таким email уже существует")
        
        if not errors:
            # Создаем пользователя
            user = User.objects.create_user(username, email, password)
            # Автоматически авторизуем после регистрации
            user = authenticate(username=username, password=password)
            login(request, user)
            return redirect('archive')
        else:
            return render(request, 'registration.html', {
                'username': username,
                'email': email,
                'errors': errors
            })
    else:
        return render(request, 'registration.html', {})

def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        
        errors = []
        
        if not username:
            errors.append(u"Введите имя пользователя")
        if not password:
            errors.append(u"Введите пароль")
        
        if username and password:
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                # Перенаправляем на страницу, с которой пришли, или на главную
                next_url = request.GET.get('next', '/')
                return redirect(next_url)
            else:
                errors.append(u"Неверное имя пользователя или пароль")
        
        return render(request, 'login.html', {
            'username': username,
            'errors': errors
        })
    else:
        return render(request, 'login.html', {})

def user_logout(request):
    logout(request)
    return redirect('archive')