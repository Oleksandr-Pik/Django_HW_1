from django.contrib import admin
from django.urls import path
from lesson_11.views import index

urlpatterns = [
    path("", index),
]
