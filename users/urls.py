from django.urls import path
from .views import RegisterView, MyTokenObtainPairView, ProtectedHelloView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", MyTokenObtainPairView.as_view(), name="login_token_obtain_pair"),  # /api/auth/login token/
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),   # /api/auth/token/refresh/
    path("fortest/", ProtectedHelloView.as_view(), name="protected_hello"),
]
