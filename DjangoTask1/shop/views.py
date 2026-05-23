from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Category
from .forms import BerryProductForm


# 1. Главная страница
def main_page(request):
    total_count = BerryProduct.objects.filter(is_available=True).count()
    return render(request, 'shop/main.html', {'total_count': total_count})


# 2. Каталог товаров
def berry_list(request):
    berries = BerryProduct.objects.filter(is_available=True)
    categories = Category.objects.all()

    category_slug = request.GET.get('category')
    if category_slug:
        berries = berries.filter(categories__slug=category_slug)

    return render(request, 'shop/list.html', {
        'berries': berries,
        'categories': categories,
        'selected_category': category_slug
    })

from .forms import CommentForm


def berry_detail(request, slug):
    berry = get_object_or_404(BerryProduct, slug=slug)
    comments = berry.comments.all()  # Получаем все комментарии к этой ягоде

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.berry = berry  # Привязываем комментарий к текущей ягоде
            comment.save()
            return redirect('shop:berry_detail', slug=slug)  # Перезагружаем страницу после отправки
    else:
        form = CommentForm()

    return render(request, 'shop/detail.html', {
        'berry': berry,
        'comments': comments,
        'form': form
    })

# 4. Форма добавления нового элемента через веб-интерфейс
@login_required(login_url='/admin/login/')
def berry_create(request):
    if request.method == 'POST':
        form = BerryProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('shop:berry_list')
    else:
        form = BerryProductForm()
    return render(request, 'shop/create.html', {'form': form})

# Контроллер для оформления заказа
from django.shortcuts import render, get_object_or_404
from django.core.mail import send_mail  # <-- ИМПОРТИРУЕМ ФУНКЦИЮ ОТПРАВКИ ПИСЕМ
from .models import BerryProduct
from .forms import OrderForm


def order_create(request, berry_id):
    berry = get_object_or_404(BerryProduct, id=berry_id)

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)

            if order.quantity <= berry.stock:
                order.save()
                berry.stock -= order.quantity
                berry.save()

                subject = f"Новый заказ №{order.id} на сайте Таежные ягоды"
                message_body = f"""
У вас новый заказ!

Товар: {berry.name} в сахаре
Количество: {order.quantity} шт.
Сумма заказа: {berry.price * order.quantity} ₽

Данные покупателя:
Email: {order.email}
Телефон: {order.phone}
Адрес доставки: {order.address}

Дата заказа: {order.created_at}
"""
                send_mail(
                    subject=subject,
                    message=message_body,
                    from_email='noreply@taiga-berries.ru',
                    recipient_list=['admin@taiga-berries.ru'],
                    fail_silently=False,
                )
                # ===================================================

                return render(request, 'shop/order_success.html', {'order': order})
            else:
                form.add_error('quantity', f'Недостаточно товара на складе. Доступно: {berry.stock} шт.')
    else:
        form = OrderForm(initial={'berry': berry})

    return render(request, 'shop/order_form.html', {'form': form, 'berry': berry})