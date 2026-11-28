from django.urls import path
from blog.views import *

app_name = 'blog'

urlpatterns = [
    path('blog', index_blog_view, name= 'index'),
    path('blog/<int:pid>', single_blog_view, name= 'single'),
    # path('blog/post/<int:pid>', test_blog_view, name= 'test'),
    path('blog/test/<int:pid>', test_blog_view, name= 'test'),
]