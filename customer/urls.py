from django.urls import path
from . import views

app_name = "customer"

urlpatterns = [
    path('', views.home, name="home"),
    path('service/', views.service, name="service"),
    path('crop/', views.crop, name="crop"),
    path('login/', views.login, name="login"),
    path('signup/', views.signup, name="signup"),
    path('about/', views.about, name="about"),
    path('logout/', views.logout_view, name='logout'),
]
