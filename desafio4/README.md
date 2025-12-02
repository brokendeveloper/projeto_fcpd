# Desafio 4: Microsserviços Independentes

## 1. Descrição e Decisões Técnicas
Este desafio ilustra a comunicação síncrona entre dois microsserviços via HTTP.
- **Service A (Provider):** Fornece uma lista crua de usuários em formato JSON na porta 5001.
- **Service B (Consumer):** Consome os dados do Service A e os apresenta formatados (HTML) na porta 5002.
- **Comunicação:** O Service B chama o Service A diretamente usando o nome de serviço DNS (`service-a`) fornecido pela rede Docker.

## 2. Funcionalidade Detalhada
1. `service-a` inicia e expõe o endpoint `/users`.
2. `service-b` inicia e aguarda requisições na raiz `/`.
3. Quando o usuário acessa `http://localhost:5002`, o `service-b` faz um GET interno para `http://service-a:5001/users`.
4. `service-b` processa o JSON recebido e retorna uma página HTML colorida baseada no status dos usuários.

## 3. Como Rodar

### Pré-requisitos
- Docker e Docker Compose instalados.

### Passo a Passo

1. **Subir os Serviços:**
   Na pasta `desafio4`, execute:
   ```bash
   docker-compose up -d --build
   ```

2. **Acessar o Service A (Dados Brutos):**
   `http://localhost:5001/users`
   Retorna JSON.

3. **Acessar o Service B (Consumidor):**
   `http://localhost:5002`
   Retorna HTML formatado consumindo dados do A.

4. **Parar e Remover:**
   ```bash
   docker-compose down
   ```
