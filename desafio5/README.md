# Desafio 5: Microsserviços com API Gateway

## 1. Descrição e Decisões Técnicas
Este desafio implementa o padrão API Gateway para centralizar o acesso a múltiplos microsserviços.
- **Users Service:** Retorna lista de usuários (Porta interna 5001).
- **Orders Service:** Retorna lista de pedidos (Porta interna 5002).
- **API Gateway (Nginx):** Atua como proxy reverso, roteando requisições externas para os serviços apropriados.
- **Decisão:** O Nginx foi escolhido pela sua eficiência e facilidade de configuração como proxy reverso estático.

## 2. Funcionalidade Detalhada
1. O cliente faz uma requisição para o Gateway na porta 8080.
2. Se a URL for `/users`, o Nginx redireciona para `users-service:5001/`.
3. Se a URL for `/orders`, o Nginx redireciona para `orders-service:5002/`.
4. Os serviços backend não são expostos diretamente ao host (não têm portas mapeadas no `docker-compose`, apenas o gateway).

## 3. Como Rodar

### Pré-requisitos
- Docker e Docker Compose instalados.

### Passo a Passo

1. **Subir a Stack:**
   Na pasta `desafio5`, execute:
   ```bash
   docker-compose up -d --build
   ```

2. **Testar via Gateway:**
   - Acessar Usuários: `http://localhost:8080/users`
   - Acessar Pedidos: `http://localhost:8080/orders`

3. **Verificar Isolamento:**
   Tente acessar `http://localhost:5001` ou `5002`. Não deve funcionar, pois apenas o Gateway está exposto.

4. **Parar e Remover:**
   ```bash
   docker-compose down
   ```
