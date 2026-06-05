from turtle import title

from django.shortcuts import render
from django.http import HttpResponse
post = [   {
    'author': 'Corey Schafer',
    'title': 'Blog Post 1',
    'content': 'First post content'
},
    {
    'author': 'Jane Doe',
    'title': 'Blog Post 2',
    'content': 'Second post content'
    }

]

# Create your views here.
def home(request):
    context = {
        'posts': post
    }
    return render(request, 'blog/home.html', context)
def about(request):
    return HttpResponse("<h1>About Page</h1>")