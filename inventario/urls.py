from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProductoListView.as_view(), name='lista'),
    path('nuevo/', views.ProductoCreateView.as_view(), name='crear'),
]