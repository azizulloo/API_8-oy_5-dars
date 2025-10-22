from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator



class Like(models.Model):
    user = models.ForeignKey('User', related_name='likes', on_delete=models.CASCADE)
    dish = models.ForeignKey('Dish', related_name='likes', on_delete=models.CASCADE)
    is_like = models.BooleanField(default=True)  # True = like, False = dislike
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'dish')  # bitta foydalanuvchi bir dishga bir marta bosishi uchun
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user} - {'Like' if self.is_like else 'Dislike'} - {self.dish}"



class Comment(models.Model):
    user = models.ForeignKey('User', related_name='comments', on_delete=models.CASCADE)
    dish = models.ForeignKey('Dish', related_name='comments', on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Comment #{self.id} by {self.user} on {self.dish}"




class User(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    is_customer = models.BooleanField(default=False)
    is_driver = models.BooleanField(default=False)
    is_restaurant_owner = models.BooleanField(default=False)

    def __str__(self):
        return self.get_full_name() or self.username




class Restaurant(models.Model):
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=255, blank=True)
    phone = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    owner = models.ForeignKey(User, related_name='restaurants', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name




class Menu(models.Model):
    restaurant = models.ForeignKey(Restaurant, related_name='menus', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} — {self.restaurant.name}"




class Dish(models.Model):
    menu = models.ForeignKey(Menu, related_name='dishes', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    available = models.BooleanField(default=True)
    image = models.ImageField(upload_to='dishes/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.menu.title})"




class Customer(models.Model):
    user = models.OneToOneField(User, related_name='customer_profile', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.user)




class Driver(models.Model):
    user = models.OneToOneField(User, related_name='driver_profile', on_delete=models.CASCADE)
    car_number = models.CharField(max_length=50, blank=True)
    status = models.CharField(max_length=50, default='available')
    image = models.ImageField(upload_to='drivers/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.user)


ORDER_STATUS_CHOICES = (
    ('pending', 'Pending'),
    ('preparing', 'Preparing'),
    ('on_the_way', 'On the way'),
    ('delivered', 'Delivered'),
    ('cancelled', 'Cancelled'),
)




class Order(models.Model):
    restaurant = models.ForeignKey(Restaurant, related_name='orders', on_delete=models.SET_NULL, null=True)
    customer = models.ForeignKey(Customer, related_name='orders', on_delete=models.SET_NULL, null=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=ORDER_STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Order #{self.id} - {self.restaurant or 'Unknown'}"




class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    dish = models.ForeignKey(Dish, related_name='+', on_delete=models.SET_NULL, null=True)
    quantity = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.dish} x {self.quantity}"




class Payment(models.Model):
    order = models.ForeignKey(Order, related_name='payments', on_delete=models.CASCADE)
    method = models.CharField(max_length=50, blank=True)
    status = models.CharField(max_length=50, default='pending')
    paid_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"Payment #{self.id} for Order #{self.order_id if self.order else '—'}"




class Delivery(models.Model):
    order = models.OneToOneField(Order, related_name='delivery', on_delete=models.CASCADE)
    driver = models.ForeignKey(Driver, related_name='deliveries', on_delete=models.SET_NULL, null=True, blank=True)
    address = models.CharField(max_length=255)
    status = models.CharField(max_length=50, default='pending')
    delivered_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"Delivery for Order #{self.order.id}"




class Review(models.Model):
    restaurant = models.ForeignKey(Restaurant, related_name='reviews', on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, related_name='reviews', on_delete=models.SET_NULL, null=True)
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review {self.rating} — {self.restaurant.name}"