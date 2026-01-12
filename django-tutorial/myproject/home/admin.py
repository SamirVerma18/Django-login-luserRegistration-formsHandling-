from django.contrib import admin
from .models import Product,Blog
# Register your models here.
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name','price','description')
    search_fields= ('name',)
    list_filter = ('price',)

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title','content','published_date')
    readonly_fields = ('published_date',)  
    search_fields = ('title',)
    list_filter = ('published_date',)
    