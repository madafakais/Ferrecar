from django.urls import path
from . import views

urlpatterns = [
    path('base', views.base_view, name='base'),
    path('', views.login_view, name='login'),
    path('jefe/', views.loginJefe, name='loginJefe'),
    path('bodeguero/', views.loginBodeguero, name='loginBodeguero'),
]