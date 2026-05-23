from django.contrib import admin
from .models import Category, CompanyCard, Supplier, BerryProduct, Order, Comment

admin.site.register(Category)
admin.site.register(CompanyCard)
admin.site.register(Supplier)

@admin.register(BerryProduct)
class BerryProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'weight', 'price', 'supplier', 'stock', 'is_available', 'image')
    prepopulated_fields = {'slug': ('name',)}
    filter_horizontal = ('categories',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    # Столбцы, которые будут видны в общем списке заказов
    list_display = ('id', 'berry', 'quantity', 'phone', 'email', 'created_at')
    # Фильтры в правой панели (можно фильтровать по дате или конкретному товару)
    list_filter = ('created_at', 'berry')
    # Поля, по которым работает строка поиска
    search_fields = ('address', 'phone', 'email', 'berry__name')
    # Сортировка: сначала новые заказы
    ordering = ('-created_at',)

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author_name', 'berry', 'created_at')
    list_filter = ('created_at', 'berry')
    search_fields = ('author_name', 'text', 'berry__name')