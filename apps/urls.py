from django.urls import path
from . import views

urlpatterns=[
    path('signup/', views.signup, name="signup"),
    path('', views.lgn, name="lgn"),
    path('logout/', views.lgt, name="lgt"),
    path('home/', views.home, name="home"),   
] 