# Guia de Configuração do Agente

Abaixo estão os principais parâmetros configuráveis do **FourSeasonsAgent** no Microsoft Foundry e o impacto de cada um no comportamento do atendimento:

| Parâmetro | Valor Recomendado | Explicação em Linguagem Simples |
| :--- | :--- | :--- |
| **`model` (Deployment)** | `gpt-4.1-mini` | Define qual "cérebro" de IA processa as perguntas. O `gpt-4.1-mini` oferece equilíbrio ideal entre velocidade de resposta, baixo custo e precisão para atendimento ao cliente. |
| **`temperature`** | `0.3` | Controla o quão criativas ou conservadoras serão as respostas do agente. Valores baixos (como `0.3`) tornam o agente mais objetivo e fiel às regras do hotel, evitando invenções. |
| **`top_p`** | `0.9` | Controla a diversidade do vocabulário escolhido pelo modelo. Mantido em `0.9`, permite respostas naturais e educadas sem perder o foco nas informações factuais. |
| **`max_tokens`** | `300` | Define o tamanho máximo da resposta gerada. Evita textos longos demais na tela do celular do hóspede e ajuda a controlar o custo por atendimento. |
| **`instructions` (System Prompt)** | Regras do Hotel | É o manual de conduta do agente: define o tom de voz cordial, os horários oficiais (check-in 14h, check-out 12h) e orienta a transferir casos complexos para a recepção humana. |
