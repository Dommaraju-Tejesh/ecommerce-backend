from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("admin/", admin.site.urls),

    # PRODUCTS
    path("api/products/", include("products.urls")),

    # USERS
    path("api/users/register/", include("users.urls")),
    path("api/users/login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/users/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
