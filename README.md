## 📝 Desenvolvimento — Modelos e Git

### 1. Verificar alterações no Git

```bash
git status
```
Verifica quais arquivos foram modificados, criados ou estão prontos para commit.

### 2. Criar uma nova branch

```bash
git switch -c feature/modelos-transacao
```
Cria uma branch para desenvolver os modelos de categorias e transações, sem alterar diretamente a `main`.

### 3. Conferir a branch atual

```bash
git branch
```
Lista as branches existentes. O `*` indica a branch em que estamos trabalhando.

### 4. Adicionar alterações

```bash
git add .
```
Adiciona os arquivos modificados e novos à área de preparação do Git.

### 5. Conferir arquivos preparados

```bash
git status
```
Verifica quais arquivos serão incluídos no próximo commit.

### 6. Criar um commit

```bash
git commit -m "feat: cria modelos de categorias e transacoes"
```
Registra as alterações realizadas, com uma mensagem que descreve o desenvolvimento.

### 7. Enviar a branch para o GitHub

```bash
git push -u origin feature/modelos-transacao
```
Publica a branch e suas alterações no repositório remoto do GitHub.

---

### 💡 Comandos Django utilizados

```bash
python manage.py check
```
Verifica se existem problemas nos modelos e nas configurações do projeto.

```bash
python manage.py makemigrations
```
Cria os arquivos de migração com base nas alterações dos modelos.

```bash
python manage.py migrate
```
Aplica as migrações ao banco de dados SQLite.

---

### 📌 Resultado do desenvolvimento

- Criação dos modelos `Categoria` e `Transacao`.
- Configuração dos campos e relacionamentos.
- Implementação dos status Paga e Pendente.
- Implementação da lógica automática da data de pagamento.
- Criação do campo `ativo` para categorias.
- Verificação e aplicação das migrações.
- Publicação das alterações na branch `feature/modelos-transacao`.
