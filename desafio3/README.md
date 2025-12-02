# Desafio 3: Orquestração com Docker Compose

## 1. Descrição e Decisões Técnicas
Este desafio foca na orquestração de múltiplos serviços interdependentes usando `docker-compose`.
- **Web:** Aplicação Flask (Python) que atua como frontend.
- **Redis:** Serviço de cache para contagem de acessos.
- **DB (Postgres):** Banco de dados relacional para persistência robusta.
- **Orquestração:** O Docker Compose gerencia a criação da rede interna, ordem de inicialização (via `depends_on`) e injeção de variáveis de ambiente.

## 2. Funcionalidade Detalhada
1. O `docker-compose` sobe primeiro os serviços `redis` e `db` (devido ao `depends_on`).
2. O serviço `web` sobe por último.
3. A aplicação Flask tenta conectar no Redis (host `redis`) e incrementar um contador.
4. A aplicação Flask tenta conectar no Postgres (host `db`) e consultar a versão do banco.
5. O resultado das conexões é exibido na rota raiz `/`.

## 3. Como Rodar

### Pré-requisitos
- Docker e Docker Compose instalados.

### Passo a Passo

1. **Subir os Serviços:**
   Na pasta `desafio3`, execute:
   ```bash
   docker-compose up -d --build
   ```

2. **Testar a Aplicação:**
   Abra seu navegador ou use curl em:
   `http://localhost:5000`

   Você deve ver uma mensagem indicando sucesso na conexão com Redis (com contador incrementando) e com o Banco de Dados.

3. **Verificar Logs:**
   ```bash
   docker-compose logs -f
   ```

4. **Parar e Remover:**
   ```bash
   docker-compose down
   ```
