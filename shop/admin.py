from django.contrib import admin

# Register your models here.

from .models import Product, Category

#admin.site.register(Product)
#admin.site.register(Category)

@admin.register(Product)
class ProductModelAdmin(admin.ModelAdmin):
    list_display = ("price","name", "slug", "description")
    search_fields = ("price","name", "slug", "description")
    prepopulated_fields = {"slug" : ("name",)}
    
@admin.register(Category)
class CategoryModelAdmin(admin.ModelAdmin):
    list_display = ("id","name", "slug", "description",)
    search_fields =("name",) #se pune virgula pentru ca avem tuplu ca si tip de date
    prepopulated_fields = {"slug" : ("name",)}