# Desafio 2: Volumes e Persistência de Dados

## 1. Descrição e Decisões Técnicas
Este desafio demonstra como persistir dados gerados por um contêiner, de forma que eles sobrevivam à remoção do próprio contêiner.
- **Aplicação:** Um script Python que escreve timestamps em um arquivo de texto (`/data/persistence_log.txt`) a cada 5 segundos.
- **Mecanismo de Persistência:** Utilizamos um **Bind Mount** (mapeamento de pasta do host) ou um **Named Volume**. Neste exemplo, focaremos no Bind Mount para facilidade de visualização local.

## 2. Funcionalidade Detalhada
1. O contêiner é iniciado com um volume montado em `/data`.
2. A aplicação escreve logs dentro de `/data`.
3. Como `/data` está mapeado para uma pasta no host, os arquivos aparecem "fora" do Docker.
4. Se o contêiner for removido, o arquivo no host permanece intacto.
5. Ao iniciar um novo contêiner mapeando o mesmo volume, ele continua escrevendo no mesmo arquivo, provando a persistência.

## 3. Como Rodar

### Pré-requisitos
- Docker instalado.

### Passo a Passo

1. **Construir a Imagem:**
   ```bash
   cd desafio2
   docker build -t desafio2-app .
   ```

2. **Rodar com Volume (Bind Mount):**
   Vamos criar uma pasta `docker-data` no diretório atual para receber os dados.
   ```bash
   mkdir docker-data
   docker run -d --name persistence-container -v $(pwd)/docker-data:/data desafio2-app
   ```

3. **Verificar a Escrita de Dados:**
   Aguarde alguns segundos e verifique o arquivo gerado no seu host:
   ```bash
   cat docker-data/persistence_log.txt
   ```

4. **Prova de Persistência (Matar e Remover):**
   ```bash
   docker stop persistence-container
   docker rm persistence-container
   ```
   Verifique se o arquivo ainda existe:
   ```bash
   cat docker-data/persistence_log.txt
   ```
   O arquivo deve estar lá com os logs antigos.

5. **Recriar e Continuar:**
   ```bash
   docker run -d --name persistence-container-2 -v $(pwd)/docker-data:/data desafio2-app
   ```
   Aguarde e leia novamente. Você verá os novos logs adicionados após os antigos.

6. **Limpeza:**
   ```bash
   docker stop persistence-container-2
   docker rm persistence-container-2
   # Opcional: remover os dados
   # rm -rf docker-data
   ```
