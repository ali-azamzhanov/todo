from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import MeView, SignupView

urlpatterns = [
    path('login/', obtain_auth_token, name='login'),
    path('jwt/login/', TokenObtainPairView.as_view(), name='jwt_login'),
    path('jwt/refresh/', TokenRefreshView.as_view(), name='jwt_refresh'),
    path('me/', MeView.as_view(), name='me'),
    path('signup/', SignupView.as_view(), name='signup'),
]
