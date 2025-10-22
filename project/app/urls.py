from rest_framework.routers import DefaultRouter

from .models import (Restaurant, Menu, Dish, Customer, User,
                     Order, OrderItem, Driver, Delivery, Payment, Review)

from .views import (RestaurantViewSet, MenuViewSet, DishViewSet, CustomerViewSet, OrderItemViewSet, UserViewSet,
                    DeliveryViewSet, OrderViewSet, DriverViewSet, PaymentViewSet, ReviewViewSet, DishViewSet, LikeViewSet, CommentViewSet)

router=DefaultRouter()

router.register("user", UserViewSet)
router.register("restuarants", RestaurantViewSet)
router.register("menu", MenuViewSet)
router.register("dish", DishViewSet)
router.register("customer", CustomerViewSet)
router.register("delivery", DeliveryViewSet)
router.register("order", OrderViewSet)
router.register("driver", DriverViewSet)
router.register("Payment", PaymentViewSet)
router.register("review", ReviewViewSet)
router.register("orderItem", OrderItemViewSet)

router.register(r'dishes', DishViewSet, basename='dish')
router.register(r'likes', LikeViewSet, basename='like')
router.register(r'comments', CommentViewSet, basename='comment')


urlpatterns = router.urls
