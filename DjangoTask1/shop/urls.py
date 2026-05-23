from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.main_page, name='main_page'),                  # Главная
    path('catalog/', views.berry_list, name='berry_list'),        # Каталог
    path('catalog/add/', views.berry_create, name='berry_create'),# Форма добавления (удалено)
    path('berry/<slug:slug>/', views.berry_detail, name='berry_detail'), # Карточка
    path('order/<int:berry_id>/', views.order_create, name='order_create'), #Заказ
]