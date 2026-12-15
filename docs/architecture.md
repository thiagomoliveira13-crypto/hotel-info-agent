# Arquitetura Técnica e Fluxo Interno ("Under the Hood")

## 1. Como as Requisições Trafegam pelo Código

Quando um hóspede envia uma pergunta pelo cliente Python (`src/agent_client.py`), os dados percorrem quatro estágios principais:

1. **Autenticação (`DefaultAzureCredential`):** Em vez de armazenar chaves estáticas no código, o SDK obtém automaticamente um token Entra ID (Azure AD) válido a partir da sessão autenticada (`az login` ou Managed Identity em produção).
2. **Percepção (`threads.create` e `messages.create`):** O cliente abre uma sessão isolada (*Thread*) e envia a entrada do usuário encapsulada em um objeto JSON contendo `role: "user"` e `content: "<pergunta>"`.
3. **Raciocínio (`runs.create_and_process`):** O serviço do Microsoft Foundry aciona o agente configurado com o modelo `gpt-4.1-mini`. O modelo avalia o histórico da thread, aplica as diretrizes de atendimento do hotel (*System Instructions*) e gera a resposta.
4. **Ação (`messages.list`):** O cliente consulta a lista atualizada de mensagens da thread, filtra a última resposta gerada pelo papel `assistant` e extrai o texto final para exibição ao hóspede.

## 2. Diagrama Visual do Fluxo de Dados

```text
[Hóspede] 
   │  1. Texto da pergunta ("Que horas é o check-out?")
   ▼
[agent_client.py] ──► Valida input não vazio + obtém token (DefaultAzureCredential)
   │  2. POST /threads & /messages (JSON: role="user", content="...")
   ▼
[Microsoft Foundry - Agents API]
   │  3. create_and_process (System Prompt + modelo gpt-4.1-mini)
   ▼
[FourSeasonsAgent]
   │  4. GET /messages (JSON: role="assistant", text.value="...")
   ▼
[Hóspede] ◄── Resposta exibida na interface
