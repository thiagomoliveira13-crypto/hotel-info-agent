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
