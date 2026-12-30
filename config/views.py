from django.http import HttpResponse

def ola(request):
    return HttpResponse("Olá, mundo!")

def texto_qualquer(request):
    return HttpResponse('Texto Qualquer')


