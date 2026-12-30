from django.urls import path
from .views import lista_eventos

urlpatterns = [
    path("", lista_eventos),
]