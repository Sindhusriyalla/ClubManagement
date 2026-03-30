from . import views
from django.urls import path
urlpatterns=[
    path('hello/',views.hello,name='h'),
    path('index/', views.index, name='index'),
    path('login/', views.loginpage, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logoutpage, name='logout'),
    path('add_food/', views.add_food, name='add_food'),
]