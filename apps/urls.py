# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
# from .views import BookViewSet
#
#
# router = DefaultRouter(trailing_slash=False)
# router.register(r'books', BookViewSet, basename='book')
#
# urlpatterns = [
#     path('', include(router.urls)),
#     path('token', TokenObtainPairView.as_view(), name='token_obtain_pair'),
#     path('token/refresh', TokenRefreshView.as_view(), name='token_refresh'),
# ]
#
# from django.urls import path
# from .views import RegisterView
#
# urlpatterns = [
#     path('api/v1/auth/register/', RegisterView.as_view()),
# ]

from rest_framework.routers import DefaultRouter
from .views import PostViewSet

router = DefaultRouter()

router.register('posts', PostViewSet)

urlpatterns = router.urls