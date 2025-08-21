from django.urls import path
from django.utils.decorators import method_decorator
from drf_yasg.utils import swagger_auto_schema
from rest_framework.permissions import AllowAny
from users.apps import UsersConfig
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from users.views import UserCreateAPIView, UserDestroyAPIView

app_name = UsersConfig.name

TokenObtainPairView = method_decorator(
    name="post",
    decorator=swagger_auto_schema(
        operation_summary="Получение JWT-токенов",
        operation_description="После авторизации доступна функция получение токена. При запросе необходимо указать "
        "email, пароль. При успешной обработке запроса выводится access токен и refresh токен.",
    ),
)(TokenObtainPairView)

TokenRefreshView = method_decorator(
    name="post",
    decorator=swagger_auto_schema(
        operation_summary="Обновление access токена",
        operation_description="Возможность обновления access токена. Для этого необходимо в запрос передать refresh "
        "токен.",
    ),
)(TokenRefreshView)

urlpatterns = [
    path('register/', UserCreateAPIView.as_view(), name='user_registration'),
    path("<int:pk>/delete/", UserDestroyAPIView.as_view(), name="user_delete"),
    path('api/token/', TokenObtainPairView.as_view(permission_classes=(AllowAny,)), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(permission_classes=(AllowAny,)), name='token_refresh'),
]