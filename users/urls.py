from django.urls import path
from . import views
urlpatterns = [
    path('create/', views.add_user.as_view(), name="create_user")
]
