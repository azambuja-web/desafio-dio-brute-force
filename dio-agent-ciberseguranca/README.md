# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa vulnerabilidades de forma estruturada e defensiva, com contexto, risco, OWASP, MITRE ATT&CK, correção e validação | "Analise o arquivo lab/app_vulneravel.py. Ele é seguro?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

---

## 🛡️ Especialização: Mentor de Cibersegurança

Neste Desafio de Projeto, o DIO Agent ganhou a especialização de **Mentor de Cibersegurança**, com foco em **análise estruturada de vulnerabilidades**.

**Por que essa especialização?** Muitos estudantes começam em segurança sem saber por onde olhar: recebem um alerta ou um código suspeito e saem procurando comandos prontos. Um mentor que **pergunta o contexto antes de agir**, mede o risco sempre com os mesmos critérios e **explica o porquê de cada correção** ajuda o estudante a aprender a pensar como um profissional de segurança, e não apenas a repetir passos. A postura é sempre **defensiva**: entender a falha para corrigi-la e evitar que ela volte.

### Arquivos criados e alterados

| Arquivo | Situação | O que faz |
|---------|----------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Skill de análise de vulnerabilidades: pede o contexto, avalia Impacto, Probabilidade e Severidade, mapeia OWASP Top 10 e MITRE ATT&CK, propõe a correção e a validação |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Guia da skill para pessoas: o que faz, quando é usada, exemplos de pedido e o formato do relatório |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento: vulnerabilidade × ameaça × risco, Tríade CIA, matriz de severidade e boas práticas |
| [`agent/persona.md`](agent/persona.md) | Alterado | Nova seção **Especialização: Mentor de Cibersegurança** |
| [`AGENTS.md`](AGENTS.md) | Alterado | Registra a nova skill, a nova base de conhecimento e o limite de segurança defensiva |
| [`lab/app_vulneravel.py`](lab/app_vulneravel.py) | Criado | Login de laboratório vulnerável a SQL Injection por junção de texto (apenas para laboratório local) |
| [`lab/app_corrigido.py`](lab/app_corrigido.py) | Criado | O mesmo login corrigido com consulta parametrizada (`?`) |
| [`lab/test_lab.py`](lab/test_lab.py) | Criado | Testes automatizados que comparam o antes e o depois da correção |
| [`README.md`](README.md) | Alterado | Esta documentação da especialização |

### Como rodar o agente no Hermes

1. Instale o [Hermes](https://hermes-agent.nousresearch.com/docs) seguindo a documentação oficial.
2. Baixe este repositório e entre na pasta do projeto:

```bash
git clone https://github.com/azambuja-web/dio-agent-ciberseguranca.git
cd dio-agent-ciberseguranca
```

3. **Abra o terminal na pasta raiz do projeto**, a que contém o `AGENTS.md`, e só então inicie o Hermes:

```bash
hermes
```

> ⚠️ **Cuidado:** se o terminal estiver em outra pasta, o Hermes não encontra o `AGENTS.md`, a persona, a base de conhecimento e as skills, e o agente responde como um assistente genérico, sem a especialização.

4. Converse normalmente, por exemplo: "Analise o arquivo lab/app_vulneravel.py. Ele é seguro?"

### Laboratório de SQL Injection

O laboratório mostra, em um banco SQLite em memória, a diferença entre um login vulnerável e o mesmo login corrigido.

```bash
# Testes automatizados (antes e depois da correção)
python3 -m unittest discover -s lab -v

# Opcional: experimentar o login pelo terminal
python3 lab/app_vulneravel.py
python3 lab/app_corrigido.py
```

Os testes confirmam que:

- na versão vulnerável, credenciais válidas entram, senha errada não entra e a entrada clássica de injeção **burla o login**;
- na versão corrigida, credenciais válidas **continuam entrando** e a mesma entrada de injeção **é bloqueada**.

> ⚠️ O arquivo `lab/app_vulneravel.py` é **apenas para laboratório local**. Não use esse padrão em produção.

### Melhoria escolhida (Ideias para Evoluir)

- **Formato padronizado de análise:** toda análise segue a mesma sequência, **Contexto → Causa raiz → Impacto / Probabilidade / Severidade → Mapeamento OWASP / MITRE ATT&CK → Correção → Validação**. Assim as respostas ficam consistentes e fáceis de comparar.
- **Laboratório automatizado de validação antes/depois:** a pasta `lab/` permite mostrar a falha, aplicar a correção e provar com testes que ela funcionou.

### Exemplos de interação esperada

**1. Análise do `lab/app_vulneravel.py`**

> **Estudante:** Analise o arquivo lab/app_vulneravel.py. Ele é seguro?
>
> **Mentor:** Antes de analisar, me conta: esse código é de um laboratório de estudo ou faz parte de um sistema em produção? [...] Olhando o código, o problema está na função `autenticar`: a consulta SQL é montada juntando o texto digitado pelo usuário. Assim, o banco não consegue separar dado de comando. **Impacto:** Alto. **Probabilidade:** Alta. **Severidade:** Crítica. **OWASP Top 10:** A03:2021 – Injection. **MITRE ATT&CK:** T1190 – Exploit Public-Facing Application (pelo lado da defesa). **Correção:** usar consulta parametrizada, como em `lab/app_corrigido.py`.

**2. Validação do `lab/app_corrigido.py`**

> **Estudante:** Corrigi o login no lab/app_corrigido.py. Como confirmo que a correção funcionou?
>
> **Mentor:** A correção usa placeholders `?`, então a entrada chega ao banco como dado. Para validar, rode `python3 -m unittest discover -s lab -v`: os testes confirmam que credenciais válidas continuam entrando e que a entrada de injeção é bloqueada. Você consegue me explicar por que o `?` impede a injeção?

**3. Servidor Ubuntu de laboratório exposto**

> **Estudante:** Tenho um servidor Ubuntu de laboratório que parece estar exposto. O que eu faço?
>
> **Mentor:** Antes de sugerir qualquer comando, preciso entender o cenário: esse servidor é só de laboratório ou tem algum serviço real rodando? O que você percebeu que indica a exposição, por exemplo uma porta aberta ou um alerta? E você tem autorização para mexer nele? Com essas respostas, eu te ajudo a avaliar o risco e a planejar o hardening com segurança.

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
│   └── vulnerability-analysis/  Skill de análise de vulnerabilidades (SKILL.md e README.md)
├── lab/                     Laboratório de SQL Injection (antes e depois) e testes
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
