from django.db import models
from django.core.validators import MinValueValidator


class Contact(models.Model):
    email = models.EmailField(
        max_length=50,
        unique=True,
        verbose_name='Электронная почта',
        help_text='Введите электронную почту'
    )
    country = models.CharField(
        max_length=50,
        verbose_name='Страна',
        help_text='Укажите страну'
    )
    city = models.CharField(
        max_length=100,
        verbose_name='Город',
        help_text='Укажите город'
    )
    street = models.CharField(
        max_length=100,
        verbose_name='Улица',
        help_text='Укажите улицу'
    )
    home_number = models.CharField(
        max_length=50,
        verbose_name='Номер дома',
        help_text='Укажите номер дома'
    )

    def __str__(self):
        return (f"Email: {self.email}\n"
                f"Страна: {self.country}\n"
                f"Город: {self.city}")

    class Meta:
        verbose_name = "Контакт"
        verbose_name_plural = "Контакты"


class Product(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name='Название',
        help_text='Укажите название продукта'
    )
    model = models.CharField(
        max_length=50,
        verbose_name='Модель',
        help_text='Укажите модель продукта'
    )
    launch_date = models.DateField(
        auto_now_add=True,
        verbose_name='Дата выхода',
        help_text='Укажите дату выхода продукта на рынок'
    )

    def __str__(self):
        return (f"Продукт: {self.name}\n"
                f"Модель: {self.model}\n"
                f"Дата выхода: {self.launch_date}")

    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"


class NetworkNode(models.Model):
    FACTORY = 'factory'
    RETAIL = 'retail'
    INDIVIDUAL = 'individual'

    NODE_TYPE_CHOICES = [
        (FACTORY, 'фабрика'),
        (RETAIL, 'розничная сеть'),
        (INDIVIDUAL, 'индивидуальный предприниматель')
    ]

    name = models.CharField(
        max_length=50,
        unique=True,
        verbose_name='Название',
        help_text='Укажите название магазина'
    )
    node_type = models.CharField(
        max_length=10,
        choices=NODE_TYPE_CHOICES,
        verbose_name='Тип звена',
        help_text='Выберите тип звена'
    )
    contacts = models.OneToOneField(
        to=Contact,
        on_delete=models.CASCADE,
        related_name='network_node',
        verbose_name='Контакты'
    )
    products = models.ManyToManyField(
        to=Product,
        related_name='network_nodes',
        verbose_name='Продукты'
    )
    supplier = models.ForeignKey(
        to='self',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='children',
        verbose_name='Поставщик',
        help_text='Укажите поставщика'
    )
    debt = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
        verbose_name='Задолженность перед поставщиком',
        help_text='Укажите задолженность перед поставщиком'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Время создания',
        help_text='Укажите время создания'
    )

    def __str__(self):
        return (f"{self.name} - {self.node_type}\n"
                f"Контакты: {self.contacts}")

    class Meta:
        verbose_name = "Звено сети"
        verbose_name_plural = "Звенья сети"

    @property
    def hierarchy_level(self):
        if self.supplier is None:
            return 0
        return self.supplier.hierarchy_level + 1
