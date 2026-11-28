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
    list_id = list(posts.values_list('id', flat=True))
    current_index = list_id.index(post.id)

    if current_index > 0:
        previous_id = list_id[current_index - 1]
        previous_post = get_object_or_404(posts, pk=previous_id)
    else:
        previous_post = None

    if current_index < len(list_id) - 1:
        next_id = list_id[current_index + 1]
        next_post = get_object_or_404(posts, pk=next_id)
    else:
        next_post = None

    context = {
        'post' : post,
        'previous_post' : previous_post,
        'next_post' : next_post,
    }
    return render(request, 'blogs/blog-single.html',context)



def test_blog_view(request,pid):
    published_posts = Post.objects.filter(published_date__lte=timezone.now(), status=True)

    posts = Post.objects.filter(status = 1)
        # post = get_object_or_404(posts, pk = pid, status = 1)
        
        ### Both of the above methods are the same reaction
    
    post = get_object_or_404(posts, pk = pid)

    id_list = list(posts.values_list('id', flat=True))
    current_index = id_list.index(post.id)

    if current_index > 0:
        previous_id = id_list[current_index - 1]
        previous_post = get_object_or_404(posts, pk=previous_id)
    else:
        previous_post = None

    if current_index < len(id_list) - 1:
        next_id = id_list[current_index + 1]
        next_post = get_object_or_404(posts, pk=next_id)
    else:
        next_post = None

    context = {
            'post' : post,
            'previous_post' : previous_post,
            'next_post' : next_post
        }
    
    for a in id_list:
        print(a)
    print(type(id_list))
    return render(request, 'blogs/test.html',context)

