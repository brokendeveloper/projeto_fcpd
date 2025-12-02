# Desafio 1: Containers em Rede

## 1. Descrição e Decisões Técnicas
Este desafio demonstra a comunicação entre dois contêineres Docker isolados, conectados através de uma rede bridge customizada.
- **Server (Container A):** Uma aplicação Python Flask simples que roda na porta 8080.
- **Client (Container B):** Um script Python que faz requisições HTTP periódicas ao Server.
- **Rede:** Uma rede bridge chamada `my-net` é usada para permitir a resolução de DNS entre os contêineres pelo nome.

## 2. Funcionalidade Detalhada
1. O usuário cria uma rede Docker.
2. O contêiner `server-container` é iniciado nesta rede.
3. O contêiner `client-container` é iniciado na mesma rede.
4. O cliente usa o hostname `server-container` (resolvido pelo Docker DNS interno) para acessar a API do servidor.

## 3. Como Rodar

### Pré-requisitos
- Docker instalado.

### Passo a Passo

1. **Criar a Rede:**
   ```bash
   docker network create my-net
   ```

2. **Construir as Imagens:**
   ```bash
   # Construir imagem do servidor
   cd server
   docker build -t desafio1-server .
   cd ..

   # Construir imagem do cliente
   cd client
   docker build -t desafio1-client .
   cd ..
   ```

3. **Rodar o Servidor:**
   ```bash
   docker run -d --name server-container --network my-net desafio1-server
   ```

4. **Rodar o Cliente:**
   ```bash
   docker run -d --name client-container --network my-net -e SERVER_URL="http://server-container:8080" desafio1-client
   ```

5. **Verificar os Logs (Prova de Funcionamento):**
   ```bash
   docker logs -f client-container
   ```
   Você deverá ver mensagens como: `Response from server: Hello from Server! Hostname: ...`

6. **Limpeza:**
   ```bash
   docker stop client-container server-container
   docker rm client-container server-container
   docker network rm my-net
   ```
