from django.shortcuts import render, get_object_or_404
from django.db import models
from blog.models import Post
from django.utils import timezone


def index_blog_view(request):
    Post.objects.filter(published_date__lte=timezone.now(), status=True).update(
        counted_views=models.F('counted_views') + 1)
    
    published_posts = Post.objects.filter(
        published_date__lte = timezone.now(), status=True)
            
    context = {
            'posts' : published_posts
                   }
    return render(request, 'blogs/blog-home.html',context)



def single_blog_view(request,pid):
    posts = Post.objects.filter(status = 1)
    # post = get_object_or_404(posts, pk = pid, status = 1)
    
    ### Both of the above methods are the same reaction

    post = get_object_or_404(posts, pk = pid)

    context = {
        'post' : post
    }
    return render(request, 'blogs/blog-single.html',context)



def test_blog_view(request):
    published_posts = Post.objects.filter(published_date__lte=timezone.now(), status=True)

    context = {
        'posts': published_posts
    }
    return render(request, 'blogs/test.html', context)


