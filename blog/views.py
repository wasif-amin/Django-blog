from django.shortcuts import render
from .models import BlogPost

def home(request):
    # Fetch all blog posts to pass to the template
    posts = BlogPost.objects.all()
    return render(request, 'index.html', {'all_posts': posts})