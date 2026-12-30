from django.test import TestCase , SimpleTestCase
from eventos.views import lista_eventos

# Create your tests here.

class teste_lista_eventos(SimpleTestCase):
    def ttest_lista_eventos_responde_com_sucesso(self):
        # Preparar e agir
        resposta =lista_eventos(None)
        self.assertEqual(resposta.status_code, 200)

