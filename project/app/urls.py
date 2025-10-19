from rest_framework.routers import DefaultRouter

from .models import (Restaurant, Menu, Dish, Customer, User,
                     Order, OrderItem, Driver, Delivery, Payment, Review)

from .views import (RestaurantViewSet, MenuViewSet, DishViewSet, CustomerViewSet, OrderItemViewSet, UserViewSet,
                    DeliveryViewSet, OrderViewSet, DriverViewSet, PaymentViewSet, ReviewViewSet)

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

urlpatterns = router.urls
