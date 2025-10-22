from django.shortcuts import render
from rest_framework import permissions
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated


from .models import (Restaurant, Menu, Dish, Customer, User,Like, Comment,
                     Order, OrderItem, Driver, Delivery, Payment, Review)


from .serializers import (UserSerializer,RestaurantSerializer, MenuSerializer, DishSerializer, CustomerSerializer,
                          OrderItemSerializer, OrderSerializer, PaymentSerializer,
                          DeliverySerializer, ReviewSerializer, DriverSerializer,
                          DishSerializer, LikeSerializer, CommentSerializer)

# Create your views here.



class DishViewSet(ModelViewSet):
    queryset = Dish.objects.all()
    serializer_class = DishSerializer
    permission_classes = [permissions.DjangoModelPermissionsOrAnonReadOnly]

class LikeViewSet(ModelViewSet):
    queryset = Like.objects.all()
    serializer_class = LikeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class UserViewSet(ModelViewSet):
    queryset=User.objects.all()
    serializer_class=UserSerializer
    permission_classes = [IsAuthenticated]

    
    
    
class RestaurantViewSet(ModelViewSet):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer
    permission_classes = [permissions.DjangoModelPermissionsOrAnonReadOnly]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
    
    
    
class MenuViewSet(ModelViewSet):
    queryset=Menu.objects.all()
    serializer_class=MenuSerializer
    
    def perform_create(self, serializer):
        restaurant = Restaurant.objects.get(owner=self.request.user)
        serializer.save(restaurant=restaurant)
    

    
    
class OrderViewSet(ModelViewSet):
    queryset=Order.objects.all()
    serializer_class=OrderSerializer
    
    
    
class OrderItemViewSet(ModelViewSet):
    queryset=OrderItem.objects.all()
    serializer_class=OrderItemSerializer
    
    
    
class DriverViewSet(ModelViewSet):
    queryset=Driver.objects.all()
    serializer_class=DriverSerializer
    
    
    
class PaymentViewSet(ModelViewSet):
    queryset=Payment.objects.all()
    serializer_class=PaymentSerializer
    
    
    
class DeliveryViewSet(ModelViewSet):
    queryset=Delivery.objects.all()
    serializer_class=DeliverySerializer
    
    
    
class ReviewViewSet(ModelViewSet):
    queryset=Review.objects.all()
    serializer_class=ReviewSerializer
    
    
    
class CustomerViewSet(ModelViewSet):
    queryset=Customer.objects.all()
    serializer_class=CustomerSerializer