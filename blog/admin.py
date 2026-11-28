from django.contrib import admin

from blog.models import Post, Category

# @admin.register(Category)
# class CategoryAdmin(admin.ModelAdmin):
#     search_fields = ('name')
admin.site.register(Category)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    date_hierarchy = 'created_date'
    empty_value_display = "-empty-"
    list_display = ('title', 'counted_views', 'status', 'published_date', 'created_date')
    # fields = ('title', 'counted_views', 'status')
    search_fields = ('title', 'content')
    list_filter = ('status','created_date',)




# admin.site.register(Post,PostAdmin)