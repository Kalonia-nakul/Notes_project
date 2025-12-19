from django.urls import path
from . import views

urlpatterns = [
    path('notes/' , views.home) ,
    path('notes/delete/<int:id>' , views.delete)
]