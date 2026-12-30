# Aglomera

Plataforma de eventos com inscrições, feita com Django.

> **Em desenvolvimento.** O projeto está na fase inicial: a estrutura está pronta e as funcionalidades estão sendo construídas aos poucos.

## Sobre o projeto

O objetivo é permitir que organizadores publiquem eventos e que participantes se inscrevam neles. É também o projeto em que estudo Django na prática, seguindo o [roadmap de Django do roadmap.sh](https://roadmap.sh/django).

## O que já existe

- App `eventos`, com o model `Evento`
- Rota `/eventos/`, que por enquanto responde com um texto simples
- Painel administrativo do Django configurado em `/painel/`
- Interface em português e fuso horário de Brasília
- `SECRET_KEY` fora do código, lida de um arquivo `.env`
- Teste automatizado da view de eventos

## Próximos passos

- [ ] Usuário customizado
- [ ] Cadastro de eventos e categorias
- [ ] Páginas públicas de eventos
- [ ] Inscrição em eventos, com controle de vagas
- [ ] Contas e permissões para organizadores e participantes
- [ ] API
- [ ] Deploy

## Tecnologias

- Python 3.14
- Django 6.1
- SQLite
- python-dotenv

## Como rodar

Os comandos abaixo são para Windows, no PowerShell.

1. Clone o repositório e entre na pasta:

   ```powershell
   git clone https://github.com/Kauan-Santos-Souza-Dev/Aglomera.git
   cd Aglomera
   ```

2. Crie e ative o ambiente virtual:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Instale as dependências:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Gere uma chave secreta:

   ```powershell
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

5. Crie um arquivo `.env` na raiz do projeto, ao lado do `manage.py`, com a chave gerada:

   ```env
   SECRET_KEY='cole-a-chave-aqui'
   ```

6. Inicie o servidor:

   ```powershell
   python manage.py runserver
   ```

7. Acesse <http://127.0.0.1:8000/eventos/>.

O servidor avisa que há migrações não aplicadas. Isso é esperado nesta fase: o banco de dados será criado depois do usuário customizado. Até lá, não é possível entrar no painel.

## Testes

```powershell
python manage.py test
```

## Estrutura

```text
Aglomera/
├── config/            # configurações e rotas do projeto
├── eventos/           # app de eventos
│   ├── migrations/    # histórico de mudanças dos models
│   ├── admin.py       # models exibidos no painel
│   ├── models.py      # estrutura dos dados
│   ├── tests.py       # testes automatizados
│   ├── urls.py        # rotas do app
│   └── views.py       # respostas de cada rota
├── manage.py          # comandos do projeto
└── requirements.txt   # dependências
```

## Autor

[Kauan-Santos-Souza-Dev](https://github.com/Kauan-Santos-Souza-Dev)