from django.contrib import admin
from django.urls import path, include
from config.views import ola, texto_qualquer

urlpatterns = [
    path('ola/', ola),
    path('banana/', texto_qualquer),
    path('painel/', admin.site.urls),
    path('eventos/' , include('eventos.urls')),
]