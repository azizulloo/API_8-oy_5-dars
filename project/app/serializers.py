from rest_framework import serializers
from .models import User, Restaurant, Menu, Dish, Customer, Driver, Order, OrderItem, Payment, Delivery, Review, Like, Comment



# Comment Serializer
class CommentSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='user', write_only=True, required=False)

    class Meta:
        model = Comment
        fields = ("id", "user", "user_id", "dish", "text", "created_at", "updated_at")
        read_only_fields = ("created_at", "updated_at", "user")



# Like Serializer
class LikeSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='user', write_only=True, required=False)
    is_like = serializers.BooleanField()

    class Meta:
        model = Like
        fields = ("id", "user", "user_id", "dish", "is_like", "created_at")
        read_only_fields = ("created_at", "user")



# User Serializer
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username", "first_name", "last_name", "email", "phone", "address", "is_customer", "is_driver", "is_restaurant_owner")




class DishSerializer(serializers.ModelSerializer):
    menu = MenuSerializer(read_only=True)
    menu_id = serializers.PrimaryKeyRelatedField(queryset=Menu.objects.all(), source='menu', write_only=True, required=False)

    menu_title = serializers.SerializerMethodField()
    restaurant_name = serializers.SerializerMethodField()
    image_url = serializers.SerializerMethodField()

    likes_count = serializers.SerializerMethodField()
    dislikes_count = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()
    comments = CommentSerializer(many=True, read_only=True)  

    class Meta:
        model = Dish
        fields = (
            "id", "name", "description", "price", "available",
            "created_at", "image_url", "menu_title", "restaurant_name",
            "menu", "menu_id",
            "likes_count", "dislikes_count", "comments_count", "comments",
        )
        read_only_fields = ("created_at", "menu", "image_url", "likes_count", "dislikes_count", "comments_count", "comments")




# Restaurant Serializer
class RestaurantSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    owner_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='owner', write_only=True, required=False)

    class Meta:
        model = Restaurant
        fields = "__all__"
        read_only_fields = ("created_at", "owner")



# Menu Serializer
class MenuSerializer(serializers.ModelSerializer):
    restaurant = RestaurantSerializer(read_only=True)
    restaurant_id = serializers.PrimaryKeyRelatedField(queryset=Restaurant.objects.all(), source='restaurant', write_only=True, required=False)
    dishes_count = serializers.SerializerMethodField()

    class Meta:
        model = Menu
        fields = "__all__"
        read_only_fields = ("created_at", "restaurant", "dishes_count")

    def get_dishes_count(self, obj):
        return obj.dishes.count()




# Customer Serializer
class CustomerSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='user', write_only=True, required=False)

    class Meta:
        model = Customer
        fields = ("id", "user", "user_id", "created_at")
        read_only_fields = ("created_at", "user")




# OrderItem Serializer
class OrderItemSerializer(serializers.ModelSerializer):
    dish_name = serializers.SerializerMethodField()
    total = serializers.SerializerMethodField()

    class Meta:
        model = OrderItem
        fields = ("id", "dish", "dish_name", "quantity", "price", "total")

    def get_dish_name(self, obj):
        return getattr(obj.dish, 'name', None)

    def get_total(self, obj):
        return float(obj.quantity or 0) * float(obj.price or 0)




# Order Serializer
class OrderSerializer(serializers.ModelSerializer):
    restaurant = RestaurantSerializer(read_only=True)
    restaurant_id = serializers.PrimaryKeyRelatedField(queryset=Restaurant.objects.all(), source='restaurant', write_only=True, required=False)
    customer = CustomerSerializer(read_only=True)
    customer_id = serializers.PrimaryKeyRelatedField(queryset=Customer.objects.all(), source='customer', write_only=True, required=False)
    items = OrderItemSerializer(many=True, read_only=True)
    items_count = serializers.SerializerMethodField()
    computed_total = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ("id", "restaurant", "restaurant_id", "customer", "customer_id", "items", "items_count", "total_price", "computed_total", "status", "created_at", "updated_at")
        read_only_fields = ("created_at", "updated_at", "items", "computed_total")

    def get_items_count(self, obj):
        return obj.items.count()

    def get_computed_total(self, obj):
        return round(sum(float(it.price or 0) * int(it.quantity or 0) for it in obj.items.all()), 2)



# Payment Serializer
class PaymentSerializer(serializers.ModelSerializer):
    order_id = serializers.SerializerMethodField()

    class Meta:
        model = Payment
        fields = ("id", "order", "order_id", "method", "status", "paid_at")

    def get_order_id(self, obj):
        return getattr(obj.order, 'id', None)



# Driver Serializer
class DriverSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='user', write_only=True, required=False)

    class Meta:
        model = Driver
        fields = ("id", "user", "user_id", "car_number", "status", "image")
        read_only_fields = ("user",)




# Delivery Serializer
class DeliverySerializer(serializers.ModelSerializer):
    driver_name = serializers.SerializerMethodField()
    order_id = serializers.SerializerMethodField()

    class Meta:
        model = Delivery
        fields = ("id", "order", "order_id", "driver", "driver_name", "address", "status", "delivered_at")

    def get_driver_name(self, obj):
        return getattr(obj.driver.user, 'username', None) if obj.driver else None

    def get_order_id(self, obj):
        return getattr(obj.order, 'id', None)




# Review Serializer
class ReviewSerializer(serializers.ModelSerializer):
    restaurant_name = serializers.SerializerMethodField()
    customer_username = serializers.SerializerMethodField()

    class Meta:
        model = Review
        fields = ("id", "restaurant", "restaurant_name", "customer", "customer_username", "rating", "comment", "created_at")

    def get_restaurant_name(self, obj):
        return getattr(obj.restaurant, 'name', None)

    def get_customer_username(self, obj):
        return getattr(obj.customer.user, 'username', None) if obj.customer else None
