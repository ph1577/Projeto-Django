# Culinária Fácil (skeleton)
Projeto de exemplo para a disciplina — Aplicativo de Receitas em Django.

## Requisitos
- Python 3.10+ (recomendo 3.11/3.12)
- pip
- virtualenv (opcional)

## Instalação (local)
1. Criar e ativar virtualenv (opcional):
   - Windows (PowerShell):
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - Linux/macOS:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

2. Instalar dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Fazer migrações:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. Criar superuser (opcional, para acessar /admin/):
   ```bash
   python manage.py createsuperuser
   ```

5. Rodar servidor:
   ```bash
   python manage.py runserver
   ```

## Observações
- As imagens enviadas ficam em `media/imagens/`.
- Em `culinariafacil/settings.py` troque `SECRET_KEY` por uma chave segura antes de publicar.
