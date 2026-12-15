# Documentação de API — FourSeasonsAgent

## Definição
**Endpoint:** É o endereço web (URL) onde um serviço ou agente na nuvem fica acessível para receber requisições HTTP e devolver respostas estruturadas.

---

## Endpoints Utilizados

| Finalidade | Método | Endpoint | Autenticação |
| :--- | :--- | :--- | :--- |
| **SDK de Agentes (Threads/Runs)** | `POST` / `GET` | `https://<recurso>.services.ai.azure.com/api/projects/<projeto>` | Bearer Token (`DefaultAzureCredential`) |
| **Chat Completions (REST Direto)** | `POST` | `https://<recurso>.services.ai.azure.com/openai/deployments/gpt-4.1-mini/chat/completions?api-version=2024-10-21` | Header `api-key` |
| **Listagem de Modelos** | `GET` | `https://<recurso>.services.ai.azure.com/openai/models?api-version=2024-10-21` | Header `api-key` |

---

## Exemplo de Requisição (JSON)

```json
{
  "messages": [
    {
      "role": "system",
      "content": "Você é o assistente virtual do hotel Four Seasons Inn."
    },
    {
      "role": "user",
      "content": "Que horas é o check-out?"
    }
  ],
  "max_tokens": 150,
  "temperature": 0.3
}
{
  "id": "chatcmpl-EvRRtk8IbW7ObeTxB8BvtzCxw9f6C",
  "object": "chat.completion",
  "model": "gpt-4.1-mini-2025-04-14",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "O horário de check-out do hotel é geralmente até às 12h00 (meio-dia). Se precisar de um horário diferente, por favor, avise para que possamos verificar a disponibilidade. Posso ajudar com mais alguma coisa?"
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 28,
    "completion_tokens": 46,
    "total_tokens": 74
  }
}
