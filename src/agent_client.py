"""
Cliente de integração com o FourSeasonsAgent no Microsoft Foundry (Azure AI Foundry).
Demonstra o ciclo Percepção -> Raciocínio -> Ação com autenticação segura via DefaultAzureCredential.
"""

import os
import sys
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Configurações carregadas via variáveis de ambiente (nunca hardcoded)
PROJECT_ENDPOINT = os.getenv(
    "PROJECT_ENDPOINT",
    "https://thiagooliveira128-8642-resource.services.ai.azure.com/api/projects/thiagooliveira128-8642",
)
AGENT_ID = os.getenv("AGENT_ID", "COLE_AQUI_O_ID_DO_SEU_AGENTE")


def consultar_agente(pergunta_usuario: str) -> str:
    """Envia uma pergunta ao agente e retorna a resposta processada."""
    # Validação prévia (evita envio de mensagens vazias que consomem tokens)
    if not pergunta_usuario or not pergunta_usuario.strip():
        raise ValueError("A pergunta do usuário não pode estar vazia.")

    # 1. Autenticação segura sem expor API Keys no código
    credential = DefaultAzureCredential()
    project_client = AIProjectClient(
        endpoint=PROJECT_ENDPOINT,
        credential=credential,
    )

    with project_client:
        # 2. PERCEPÇÃO: Criação da thread e registro da entrada do usuário (content)
        thread = project_client.agents.threads.create()
        project_client.agents.messages.create(
            thread_id=thread.id,
            role="user",
            content=pergunta_usuario.strip(),
        )

        # 3. RACIOCÍNIO: Execução do agente sobre a thread (create_and_process)
        run = project_client.agents.runs.create_and_process(
            thread_id=thread.id,
            agent_id=AGENT_ID,
        )

        if run.status == "failed":
            raise RuntimeError(f"Falha na execução do agente: {run.last_error}")

        # 4. AÇÃO: Leitura das mensagens retornadas (messages.list)
        messages = project_client.agents.messages.list(thread_id=thread.id)
        for msg in messages:
            if msg.role == "assistant" and msg.text_messages:
                return msg.text_messages[-1].text.value

    return "Nenhuma resposta foi gerada pelo agente."


if __name__ == "__main__":
    pergunta_exemplo = "Que horas é o check-out e qual é a política para animais de estimação?"
    print(f"Usuário: {pergunta_exemplo}\n")
    try:
        resposta = consultar_agente(pergunta_exemplo)
        print(f"FourSeasonsAgent: {resposta}")
    except Exception as erro:
        print(f"[ERRO] Não foi possível obter resposta do agente: {erro}", file=sys.stderr)
