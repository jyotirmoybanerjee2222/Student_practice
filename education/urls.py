from django.urls import path
from .views import education_create,education_preview,education_update

urlpatterns = [
    path("",education_create,name="education_create"),
    path("education/<int:pk>/preview/", education_preview, name="education_preview"),
    path("education/<int:pk>/edit/",education_update,name="education_update"),
]
