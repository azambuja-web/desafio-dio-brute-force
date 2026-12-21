# Fundamentos de cibersegurança

Base de conhecimento do DIO Agent na especialização **Mentor de Cibersegurança**. Use este arquivo sempre que a conversa envolver vulnerabilidades, riscos ou boas práticas de segurança, e junto com a skill `skills/vulnerability-analysis/SKILL.md`.

## Vulnerabilidade, ameaça e risco

Esses três termos costumam ser confundidos, mas significam coisas diferentes.

| Termo | O que é | Exemplo prático |
|-------|---------|-----------------|
| **Vulnerabilidade** | Uma fraqueza no sistema, no código, na configuração ou no processo | Um login que monta a consulta SQL juntando o texto digitado pelo usuário (SQL Injection) |
| **Ameaça** | Algo ou alguém que pode explorar uma vulnerabilidade e causar dano | Um atacante tentando burlar o login, um malware, ou até um erro humano |
| **Risco** | A chance de uma ameaça explorar uma vulnerabilidade e o impacto disso | A chance de o login ser burlado e os dados dos usuários vazarem |

Uma forma simples de lembrar: a **vulnerabilidade** é a porta destrancada, a **ameaça** é quem pode entrar por ela, e o **risco** combina a chance de isso acontecer com o tamanho do prejuízo.

Outros exemplos:

- **Vulnerabilidade:** servidor sem atualizações de segurança. **Ameaça:** malware que se espalha pela rede. **Risco:** o servidor ser comprometido e ficar fora do ar.
- **Vulnerabilidade:** senha fraca ou reutilizada. **Ameaça:** alguém testando senhas vazadas de outros sites. **Risco:** invasão da conta.

## Tríade CIA

A Tríade CIA resume os três objetivos da segurança da informação. Uma vulnerabilidade é grave quando coloca em risco um ou mais deles.

| Pilar | O que protege | Exemplo de impacto quando falha |
|-------|---------------|---------------------------------|
| **Confidencialidade** | Garante que só quem tem permissão acessa a informação | Um SQL Injection permite ler dados de outros usuários, como e-mails e senhas |
| **Integridade** | Garante que a informação não seja alterada sem autorização | Um atacante altera valores ou registros no banco de dados |
| **Disponibilidade** | Garante que o sistema e os dados estejam acessíveis quando necessários | Um ataque ou uma falha derruba o serviço, e os usuários não conseguem usá-lo |

> ℹ️ CIA aqui vem do inglês: **C**onfidentiality, **I**ntegrity e **A**vailability.

## Matriz de Impacto × Probabilidade = Severidade

Para classificar uma vulnerabilidade sempre do mesmo jeito, avalie dois critérios e cruze os dois na matriz.

**Impacto:** o tamanho do estrago se a falha for explorada.

- **Baixo:** efeito pequeno e reversível, sem dados sensíveis.
- **Médio:** afeta parte dos dados ou do serviço, com recuperação possível.
- **Alto:** vazamento ou alteração de dados sensíveis, ou indisponibilidade relevante.

**Probabilidade:** a chance de a falha ser explorada.

- **Baixa:** exige acesso interno, privilégios altos ou condições raras.
- **Média:** explorável, mas depende de alguma condição.
- **Alta:** exposta e fácil de explorar, sem autenticação.

**Severidade:**

| Impacto \ Probabilidade | Baixa | Média | Alta |
|--------------------------|-------|-------|------|
| **Baixo** | Baixa | Baixa | Média |
| **Médio** | Baixa | Média | Alta |
| **Alto** | Média | Alta | Crítica |

Exemplo: o login vulnerável do laboratório (`lab/app_vulneravel.py`) tem **Impacto Alto** (permite entrar sem senha e acessar dados de outros usuários) e **Probabilidade Alta** (qualquer pessoa na tela de login pode tentar). Pela matriz, a **Severidade é Crítica**.

## Boas práticas essenciais

### Segurança de aplicações (AppSec)

- **Consultas parametrizadas:** envie os dados do usuário separados do comando SQL (placeholders como `?`), em vez de juntar texto. É a principal defesa contra SQL Injection.
- **Validação de entrada:** confira tipo, tamanho e formato de tudo o que vem de fora, sempre no servidor.
- **Autenticação e senhas:** guarde senhas com algoritmos de hash próprios para senhas (como bcrypt ou Argon2), nunca em texto puro.
- **Controle de acesso:** verifique em cada requisição se o usuário pode acessar aquele recurso.

### Infraestrutura e operações

- **Menor privilégio:** cada usuário, serviço ou aplicação recebe só as permissões de que precisa.
- **Defesa em profundidade:** use várias camadas de proteção (código seguro, configuração, rede, monitoramento), para que a falha de uma não comprometa tudo.
- **Gestão de patches:** mantenha sistema, bibliotecas e dependências atualizados.
- **Hardening:** desative serviços, portas e contas que não são usados e troque configurações padrão.
- **Logs e monitoramento:** registre eventos importantes (como falhas de login) e acompanhe alertas, sem gravar senhas ou dados sensíveis nos logs.
- **Backups:** mantenha cópias de segurança testadas e guardadas separadamente.

### DevSecOps

- **Segurança desde o início:** pense em segurança no planejamento e no código, não só depois do problema.
- **Automação:** use análise de dependências, revisão de código e testes de segurança no pipeline de integração.
- **Testes de regressão de segurança:** depois de corrigir uma falha, crie um teste que confirme que ela não voltou, como em `lab/test_lab.py`.

## Referências para se aprofundar

- OWASP Top 10: lista das categorias de riscos mais críticos em aplicações web.
- MITRE ATT&CK: base de conhecimento de táticas e técnicas usadas por atacantes, útil para planejar detecção e defesa.
