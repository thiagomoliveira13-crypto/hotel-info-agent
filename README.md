Markdown
# 🏨 FourSeasonsAgent — Assistente Virtual de Informações Hoteleiras

Portfólio técnico de desenvolvimento de Agentes de IA construído sobre o **Microsoft Foundry (Azure AI Foundry)** utilizando o modelo **`gpt-4.1-mini`**.

---

## 📋 Visão Geral do Projeto

O **FourSeasonsAgent** é um agente conversacional projetado para automatizar o atendimento de pré-reserva e dúvidas frequentes de hóspedes do hotel **Four Seasons Inn**. O sistema interpreta consultas em linguagem natural sobre horários de check-in/check-out, política de pets, comodidades, tarifas e serviços locais, entregando respostas rápidas, precisas e alinhadas às diretrizes do estabelecimento — reduzindo filas na recepção e garantindo suporte 24/7.

---

## 🎯 Histórias de Usuário (User Stories)

* **Confirmação rápida de regras e comodidades:** *"Sara, uma hóspede viajando a trabalho com seu cão de pequeno porte, utiliza o assistente virtual antes de sair de casa para confirmar a política de pets do hotel e o horário de funcionamento do restaurante — obtendo resposta imediata sem precisar aguardar na linha telefônica da recepção."*
* **Planejamento de chegada e saída:** *"Carlos, um turista estrangeiro com voo noturno, consulta o agente pelo celular para verificar os horários padrão de check-in/check-out e as opções de guarda-volumes, organizando seu roteiro com tranquilidade."*

---

## 🏗️ Arquitetura e Fluxo de Execução (Percepção – Raciocínio – Ação)

O agente opera seguindo o ciclo **Percepção → Raciocínio → Ação** via Azure AI Foundry SDK (`AIProjectClient`) e chamadas REST:

```text
+---------------+      1. Entrada (content)       +-----------------------+
|               | ------------------------------> |                       |
|    Usuário    |                                 |   Aplicação Cliente   |
|   (Hóspede)   | <------------------------------ | (SDK / REST + Auth)   |
|               |      4. Resposta (messages)     |                       |
+---------------+                                 +-----------------------+
                                                          |       ^
                                     2. Processamento     |       | 3. Inferência &
                                     (create_and_process) v       |    JSON Response
                                                  +-----------------------+
                                                  |  Microsoft Foundry    |
                                                  |  (FourSeasonsAgent /  |
                                                  |     gpt-4.1-mini)     |
                                                  +-----------------------+
Percepção (content): A aplicação recebe a mensagem do hóspede e valida se o texto não está vazio antes de encapsulá-lo em uma thread de conversa.

Raciocínio (create_and_process): O Microsoft Foundry combina o histórico da thread, as instruções de sistema do hotel (System Prompt) e os parâmetros do modelo gpt-4.1-mini para formular a resposta.

Ação (messages.list): A resposta estruturada em JSON retorna à aplicação cliente, que extrai o conteúdo textual e o exibe ao usuário.

Alt Text do Diagrama: Diagrama de fluxo mostrando o usuário enviando uma pergunta à aplicação cliente, que autentica a requisição e a envia ao endpoint do agente no Microsoft Foundry (gpt-4.1-mini), retornando a resposta processada em JSON pelo mesmo caminho.

📂 Estrutura do Repositório
Plaintext
hotel-info-agent/
├── src/
│   └── agent_client.py          # Código principal de integração com o Azure AI Foundry SDK
├── docs/
│   ├── architecture.md          # Detalhamento técnico da arquitetura e fluxo JSON
│   ├── api-reference.md         # Documentação de endpoints, payloads e tratamento de erros
│   └── configuration-guide.md   # Guia de parâmetros do modelo (temperature, top-p, tokens)
├── tests/
│   └── test_agent.py            # Testes automatizados de fluxo normal, borda e autenticação
├── requirements.txt             # Dependências Python do projeto
└── README.md                    # Documentação principal do portfólio
⚙️ Como Configurar e Instalar
Pré-requisitos
Python 3.10 ou superior

Conta ativa no Microsoft Foundry (Azure AI Foundry) com o modelo gpt-4.1-mini implantado

Azure CLI instalada (az login) ou variáveis de ambiente configuradas

Passo a passo
Clone o repositório:

Bash
git clone [https://github.com/SEU-USUARIO/hotel-info-agent.git](https://github.com/SEU-USUARIO/hotel-info-agent.git)
cd hotel-info-agent
Crie e ative um ambiente virtual:

Bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate
Instale as dependências:

Bash
pip install -r requirements.txt
Autentique-se via Azure CLI (sem expor chaves no código):

Bash
az login
Configure o endpoint do projeto:

Bash
export PROJECT_ENDPOINT="[https://SEU-RECURSO.services.ai.azure.com/api/projects/SEU-PROJETO](https://SEU-RECURSO.services.ai.azure.com/api/projects/SEU-PROJETO)"
export AGENT_ID="SEU_AGENT_ID"
🚀 Exemplo de Uso
Bash
python src/agent_client.py
Saída esperada no terminal:

Plaintext
Usuário: Que horas é o check-out e vocês aceitam pets?
FourSeasonsAgent: O horário padrão de check-out é até às 12h00 (meio-dia). Aceitamos animais de estimação de pequeno porte (até 10 kg) mediante taxa adicional de higienização. Posso ajudar com mais alguma informação?
📸 Demonstração (Screenshots & Vídeo)
🎥 Vídeo Demo (2 min): [Insira aqui o link do seu vídeo no YouTube / Loom / Drive]

🖼️ Playground em Ação:

💡 Reflexão e Lições Aprendidas
O que funcionou bem: A definição clara das instruções de sistema (System Prompt) manteve o agente focado no domínio hoteleiro, respondendo de forma cordial e recusando assuntos fora de escopo. A separação entre a camada de cliente e as credenciais garantiu segurança durante os testes.

Desafios enfrentados: Durante os testes iniciais via API REST no PowerShell, enfrentei erros 401 Unauthorized causados por duas situações: (1) utilização da URL completa de projeto (/api/projects/...) em rotas que exigiam o endpoint base do recurso, e (2) falha na captura interativa da chave via Read-Host ao colar blocos múltiplos de comandos. Além disso, testes de caso de borda revelaram que o modelo aceita mensagens vazias (200 OK), consumindo tokens desnecessariamente.

Como resolvi: Validei o tamanho da string de credencial em memória antes das requisições, ajustei o endpoint base para chamadas REST e adicionei validação prévia de entrada vazia no código cliente, além de migrar a aplicação principal para DefaultAzureCredential (eliminando chaves estáticas).

O que faria diferente na próxima vez: Implementaria desde o início um conjunto automatizado de testes de regressão com pytest, adicionaria uma base de conhecimento estruturada (RAG / Azure AI Search) com o regulamento interno completo do hotel e configuraria telemetria de latência e consumo de tokens via Azure Application Insights.

🤝 Contribuição e Licença
Contribuições são bem-vindas! Abra uma Issue para sugerir melhorias ou envie um Pull Request seguindo o padrão de commits claros.

Distribuído sob a licença MIT. Consulte o arquivo LICENSE para mais detalhes.
