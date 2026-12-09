## 📝 Desenvolvimento — FLUXO

### 1. Preparação do ambiente

**Criar o ambiente virtual:**

```bash
py -m venv venv
```

**Ativar o ambiente virtual (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Instalar as dependências do projeto:**

```bash
python -m pip install -r requirements.txt
```

### 2. Executar o projeto Django

**Iniciar o servidor local:**

```bash
python manage.py runserver
```

Acessar pelo navegador:

```text
http://127.0.0.1:8000/
```

Painel administrativo:

```text
http://127.0.0.1:8000/admin/
```

**Criar um superusuário (quando necessário):**

```bash
python manage.py createsuperuser
```

### 3. Desenvolvimento dos modelos

Arquivo utilizado: `financeiro/models.py`

Modelos desenvolvidos:

- `Categoria`: nome, tipo e status de ativação.
- `Transacao`: descrição, valor, data, categoria, status e data de pagamento.

Também foram implementados:
- Relacionamento com `ForeignKey`.
- Proteção de categorias com `on_delete=models.PROTECT`.
- Opções de status com `choices`.
- Data atual com `date.today()`.
- Método `save()` personalizado para controlar a data de pagamento.

### 4. Verificar os modelos

```bash
python manage.py check
```

Verifica se existem problemas na configuração do Django.

### 5. Criar as migrações

```bash
python manage.py makemigrations
```

Gera os arquivos de migração a partir das alterações nos modelos.

### 6. Aplicar as migrações

```bash
python manage.py migrate
```

Aplica as alterações ao banco de dados SQLite.

### 7. Configurar o Git e GitHub

**Verificar alterações:**

```bash
git status
```

**Criar uma nova branch:**

```bash
git switch -c feature/modelos-transacao
```

**Conferir as branches:**

```bash
git branch
```

**Adicionar os arquivos modificados e novos:**

```bash
git add .
```

**Conferir os arquivos preparados:**

```bash
git status
```

**Criar um commit:**

```bash
git commit -m "feat: cria modelos de categorias e transacoes"
```

**Enviar a branch ao GitHub:**

```bash
git push -u origin feature/modelos-transacao
```

---

### 📌 Resultado do desenvolvimento

- Ambiente virtual configurado.
- Dependências instaladas.
- Modelos `Categoria` e `Transacao` desenvolvidos.
- Regras de pagamento implementadas.
- Migrações criadas e aplicadas.
- Branch `feature/modelos-transacao` publicada no GitHub.
