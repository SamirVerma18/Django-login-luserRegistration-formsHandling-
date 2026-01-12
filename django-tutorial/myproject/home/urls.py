from django.urls import path
from . import views
urlpatterns = [
    path('', views.home_page,name="home"),
    path('about/', views.about_page,name="about"),
    path('addproduct/', views.add_product,name="addproduct"),
    path('signup/', views.signup_page,name="signup"),
    path('login/', views.login_page,name="login"),
    path('logout/', views.logout_page,name="logout"),

]