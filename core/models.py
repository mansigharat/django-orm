
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError
from django.db.models.functions import Lower
from django.db.models import Q


def validate_restaurant_name(value):
    if not value.startswith('a'):
        raise ValidationError("Restaurant name must begin with 'a'")


class Restaurant(models.Model):

    class TypeChoices(models.TextChoices):
        INDIAN = 'IN', 'Indian'
        CHINESE = 'CH', 'Chinese'
        ITALIAN = 'IT', 'Italian'
        GREEK = 'GR', 'GREEK'
        MEXICAN = 'MX', 'Mexican'
        FASTFOOD = 'FF', 'Fastfood'
        OTHER = 'OT', 'Other'

    name = models.CharField(
        max_length=100,
        validators=[validate_restaurant_name],
        unique=True
    )

    website = models.URLField(default="")
    date_opened = models.DateField()

    latitude = models.FloatField(
        validators=[
            MinValueValidator(-90),
            MaxValueValidator(90)
        ]
    )

    longitude = models.FloatField(
        validators=[
            MinValueValidator(-180),
            MaxValueValidator(180)
        ]
    )

    restaurant_type = models.CharField(
        max_length=2,
        choices=TypeChoices.choices
    )

    capacity = models.PositiveSmallIntegerField(
        null=True,
        blank=True
    )

    nickname = models.CharField(
        max_length=200,
        null=True,
        blank=True
    )

    class Meta:
        ordering = [Lower('name')]
        get_latest_by = 'date_opened'

        constraints = [
            models.CheckConstraint(
                name='valid_latitude',
                condition=Q(
                    latitude__gte=-90,
                    latitude__lte=90
                ),
                violation_error_message='Invalid latitude'
            ),

            models.CheckConstraint(
                name='valid_longitude',
                condition=Q(
                    longitude__gte=-180,
                    longitude__lte=180
                ),
                violation_error_message='Invalid longitude'
            )
        ]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        print(self._state.adding)
        super().save(*args, **kwargs)


class Staff(models.Model):

    name = models.CharField(max_length=128)

    restaurants = models.ManyToManyField(
        Restaurant,
        through='StaffRestaurant'
    )

    def __str__(self):
        return self.name


class StaffRestaurant(models.Model):

    staff = models.ForeignKey(
        Staff,
        on_delete=models.CASCADE
    )

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='staff_members'
    )

    salary = models.FloatField(null=True)


class Rating(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='ratings'
    )

    rating = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5)
        ]
    )

    def __str__(self):
        return f"Rating : {self.rating}"

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(
                    rating__gte=1,
                    rating__lte=5
                ),
                name='rating_value_valid',
                violation_error_message=(
                    "Rating invalid: must fall between 1 and 5"
                )
            )
        ]


class Sale(models.Model):

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.SET_NULL,
        null=True,
        related_name='sales'
    )

    income = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    expenditure = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    datetime = models.DateTimeField()


class Product(models.Model):

    name = models.CharField(max_length=128)

    number_in_stock = models.PositiveSmallIntegerField()

    def __str__(self):
        return self.name


class Order(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    number_of_items = models.PositiveSmallIntegerField()

    def __str__(self):
        return f'{self.number_of_items} x {self.product.name}'
