from django.urls import path
from emprendimientos import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('productos/nuevo/', views.producto_create, name='producto_create'),
    path('ideas/nuevo/', views.idea_create, name='idea_create'),
]
