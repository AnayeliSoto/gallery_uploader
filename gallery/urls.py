from django.urls import path
from . import views

app_name = 'gallery'

urlpatterns = [
    path('', views.ImageListView.as_view(), name='list'),
    path('upload/', views.ImageUploadView.as_view(), name='upload'),
    path('images/<int:pk>/', views.ImageDetailView.as_view(), name='detail'),
]
