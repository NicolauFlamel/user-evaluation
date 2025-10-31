# LinkedIn Profile Analyzer

Aplicação full-stack para analisar a aderência de profissionais cadastrados a uma vaga enviada pelo usuário. O backend em FastAPI processa os dados, consulta o modelo **phi3** via Ollama e retorna os perfis mais compatíveis; o frontend exibe o formulário da vaga e os resultados.

## Visão Geral
- **Backend** (`backend/`): API FastAPI que lê os dados dos candidatos de `dataset.csv`, filtra por conhecimentos obrigatórios e solicita ao Ollama uma avaliação detalhada.
- **Frontend** (`frontend/`): página estática (HTML/CSS/JS) que envia a vaga para a API e lista os candidatos recomendados.
- **Dependências externas**: serviço Ollama instalado localmente com o modelo `phi3` disponível para uso.

## Pré-requisitos
- Python 3.10+ com `pip`.
- Node/npm (opcional, apenas se preferir servir o frontend com alguma ferramenta do ecossistema).
- [Ollama](https://ollama.com) instalado e em execução, com o modelo `phi3` previamente baixado (`ollama pull phi3`).

## Configuração do Backend
1. A partir da raiz do projeto, crie e ative um ambiente virtual (opcional, porém recomendado):
   ```bash
   cd backend
   python -m venv .venv
   source .venv/bin/activate  # Linux/macOS
   .venv\Scripts\activate      # Windows PowerShell
   ```
2. Instale as dependências:
   ```bash
   pip install fastapi uvicorn pandas python-ollama
   ```
3. Verifique se o serviço Ollama está ativo e o modelo `phi3` disponível:
   ```bash
   ollama run phi3 "ping"
   ```

## Executando o Backend
1. Inicie a API FastAPI:
   ```bash
   cd backend
   uvicorn main:app --reload --port 8000
   ```
2. A API ficará acessível em `http://localhost:8000/analyze`.

> **Observação**: o arquivo `dataset.csv` já contém perfis de exemplo. Ajuste ou substitua o arquivo conforme necessário.

## Executando o Frontend
O frontend é estático, portanto pode ser aberto diretamente no navegador ou servido por um servidor local.

- **Opção 1 – Abrir diretamente**: abra `frontend/index.html` no navegador e utilize a aplicação. (Alguns navegadores podem bloquear requisições `fetch` a `http://localhost:8000`; se isso ocorrer, utilize um servidor local.)

- **Opção 2 – Servidor estático via Python**:
  ```bash
  cd frontend
  python -m http.server 5500
  ```
  Depois acesse `http://localhost:5500` no navegador.

- **Opção 3 – Utilizando alguma ferramenta do Node** (exemplo com `serve`):
  ```bash
  npm install -g serve
  cd frontend
  serve .
  ```

Garanta que o backend esteja rodando antes de testar o frontend; o JavaScript fará requisições para `http://localhost:8000/analyze`.

## Desenvolvimento
- Ajuste o prompt ou tratamento dos resultados em `backend/ollama_client.py`.
- Personalize a interface em `frontend/style.css`.
- Substitua `frontend/app.js` caso deseje alterar o comportamento de envio/recebimento de dados.

## Testes e Debug
- Monitore o terminal do backend para ver logs e mensagens retornadas pelo Ollama.
- Utilize as ferramentas de desenvolvedor do navegador para inspecionar as requisições (aba Network) e mensagens de erro no console.

