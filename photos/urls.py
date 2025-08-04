# photos/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_photo, name='upload_photo'),  # For uploading photos
    path('list/', views.photo_list, name='photo_list'),  # List uploaded photos
    path('<int:id>/update/', views.update_photo, name='update_photo'),  # Update photo
    path('<int:id>/delete/', views.delete_photo, name='delete_photo'),  # Delete photo
]
