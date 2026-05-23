from django.db import models


class Category(models.Model):
    title = models.CharField(max_length=50, unique=True, verbose_name="Категория (напр. В сахаре)")
    slug = models.SlugField(max_length=50, unique=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class CompanyCard(models.Model):
    inn = models.CharField(max_length=12, unique=True, verbose_name="ИНН")
    legal_address = models.TextField(verbose_name="Юридический адрес")
    registration_date = models.DateField(verbose_name="Дата регистрации")

    def __str__(self):
        return f"Карточка ИНН: {self.inn}"

    class Meta:
        verbose_name = "Карточка предприятия"
        verbose_name_plural = "Карточки предприятий"


class Supplier(models.Model):
    company_name = models.CharField(max_length=100, verbose_name="Название артели")
    region = models.CharField(max_length=100, verbose_name="Регион сбора")

    company_card = models.OneToOneField(
        CompanyCard,
        on_delete=models.PROTECT,
        verbose_name="Карточка предприятия"
    )

    def __str__(self):
        return self.company_name

    class Meta:
        verbose_name = "Поставщик"
        verbose_name_plural = "Поставщики"


class BerryProduct(models.Model):
    WEIGHT_CHOICES = [
        (100, '100 г'),
        (250, '250 г'),
        (500, '500 г'),
    ]

    name = models.CharField(max_length=100, verbose_name="Название ягоды (напр. Морошка)")
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(verbose_name="Описание товара")
    weight = models.PositiveIntegerField(choices=WEIGHT_CHOICES, default=250, verbose_name="Вес упаковки")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена (руб.)")
    stock = models.PositiveIntegerField(default=0, verbose_name="Остаток (шт.)")
    is_available = models.BooleanField(default=True, verbose_name="В продаже")

    # Было: image_url = models.URLField(blank=True, verbose_name="Ссылка на фото")
    # Стало:
    image = models.ImageField(upload_to='berries/', blank=True, null=True, verbose_name="Фотография ягоды")

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Добавлено")

    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name='berries', verbose_name="Поставщик")
    categories = models.ManyToManyField(Category, related_name='berries', verbose_name="Категории")

    def __str__(self):
        return f"{self.name} ({self.weight} г)"

    class Meta:
        verbose_name = "Ягода"
        verbose_name_plural = "Ягоды"


from django.core.validators import MinValueValidator, RegexValidator


class Order(models.Model):
    # Связь "Один-ко-многим": у одного товара может быть много заказов
    berry = models.ForeignKey(
        BerryProduct,
        on_delete=models.CASCADE,
        related_name='orders',
        verbose_name="Заказанный товар"
    )
    quantity = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)],
        verbose_name="Количество (шт.)"
    )

    # Поля с обязательной валидацией данных
    address = models.TextField(verbose_name="Реальный адрес доставки")
    email = models.EmailField(verbose_name="Email для связи")

    # Валидатор для номера телефона (разрешает форматы +7... или 8...)
    phone_regex = RegexValidator(
        regex=r'^\+?7?\d{10,11}$',
        message="Номер телефона должен быть в формате: '+79991234567' или '89991234567'."
    )
    phone = models.CharField(
        validators=[phone_regex],
        max_length=12,
        verbose_name="Номер телефона"
    )

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата заказа")

    def __str__(self):
        return f"Заказ №{self.id} — {self.berry.name} ({self.quantity} шт.)"

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"


from django.core.validators import RegexValidator


class Comment(models.Model):
    berry = models.ForeignKey(
        BerryProduct,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name="Товар"
    )
    author_name = models.CharField(max_length=100, verbose_name="Ваше имя")

    email = models.EmailField(verbose_name="Email автора")

    phone_regex = RegexValidator(
        regex=r'^\+?7?\d{10,11}$',
        message="Номер телефона должен быть в формате: '+79991234567' или '89991234567'."
    )
    phone = models.CharField(
        validators=[phone_regex],
        max_length=12,
        verbose_name="Номер телефона"
    )

    text = models.TextField(verbose_name="Текст комментария")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата публикации")

    class Meta:
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"
        ordering = ['-created_at']

    def __str__(self):
        return f"Отзыв от {self.author_name} к {self.berry.name}"