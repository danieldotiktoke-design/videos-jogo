# NOOB vs 999,999X MINER — histórico de melhorias

Versão ao vivo (título): **v1.2**

## 2026-12-09 — v1.2: contagem para o próximo evento (PUBLICADA)

**O que mudou**
- O servidor publica `workspace:SetAttribute("ProximoEventoFim")` (horário do servidor) a cada espera do agendador de eventos (`SistemaEventos`).
- Nova ficha no topo da tela (`EventosUI`): "Próximo evento em m:ss". Some enquanto um evento está ativo.
- Sem mudança em saves, economia ou monetização.

**Testado em Play**
- Atributo definido, ficha visível com contagem correta; ao forçar um evento (`ForcarEvento = "baus"`) a ficha some. Console sem erros. Captura conferida.

**Publicação:** feita via Alt+P no Studio (funcionou desta vez). Título `[v1.2]` e descrição com WHAT'S NEW v1.2 atualizados por Open Cloud e conferidos. A v1.1 (login diário) já estava no ar.

**Ideias para a próxima vez**
- Marcador (badge) no botão Metas quando houver novidade.
- Conferir painéis em tela de celular (Device Simulator); a ficha nova fica logo abaixo da barra "Próxima área".
- Missões diárias extras ligadas a eventos (ex.: abrir 3 baús).
- Tradução da UI/descrição.

## 2026-12-08 — v1.1: recompensa de login diário (NÃO PUBLICADA)

**O que mudou** (salvo no Roblox, versão 81 do place)
- O servidor paga uma vez por dia, ao entrar, com ciclo de 7 dias: 2, 3, 4, 5, 6, 8 e 15 minutos da renda do nível.
- Pular um dia volta ao dia 1. O dia vira à meia-noite de Brasília, como nas missões.
- Aviso na tela ao receber e um quadro no topo de Metas > Missões com o dia do ciclo e o valor de amanhã.
- Arquivos: `ConfigMeta`, `SistemaMissoes`, `MetasUI`.
- Save: só campos opcionais novos em `Meta` (`LoginDia`, `LoginSeq`). `VERSAO_DADOS` continua 4.

**Testado em Play**
- Mesmo dia não paga; dias seguidos sobem a sequência; dia 7 e volta ao dia 1; dia pulado reinicia.
- Save sem os campos, valores inválidos e data no futuro tratados. Sem erros no console. Painel conferido por captura.

**Como testar**
- Entrar no jogo, ver o aviso "Login diário" e abrir Metas > Missões.
- Entrar de novo no mesmo dia não deve pagar.
- Dica: `require` pelo executor de comandos usa outra cópia de `EstadoJogo`; para testar o estado do servidor, use um Script temporário durante o Play.

**Publicação: não feita.** O Windows bloqueou o mouse do controle do computador (UIPI).
Para publicar: na janela do Studio com o jogo aberto, `Arquivo > Publicar no Roblox` (Alt+P).
Uma janela extra do Studio (tela inicial) ficou aberta e pode ser fechada.
Título e descrição não foram alterados.

Depois de publicar, usar o título `🪨 NOOB vs 🔥 999,999X MINER! [v1.1]` e trocar a seção WHAT'S NEW por:

```
🆕 WHAT'S NEW IN v1.1
🔥 Daily login rewards: get free money every day you come back!
📅 7-day streak with a big reward on day 7!
📋 Check your streak and tomorrow's reward in the goals menu!
```

**Rodada de teste (2026-12-08, disparo manual)**
- A v1.1 continuava no place. Novo teste rápido em Play: dados carregaram, login pago, sem erros no console.
- Nova tentativa de publicar: clique do mouse bloqueado outra vez (UIPI). Acesso ao Studio no controle do computador foi concedido.
- `universe:read` funcionou. `universe:write` não foi testado, porque título e descrição só mudam depois de publicar.
- Nenhuma melhoria nova foi empilhada enquanto a v1.1 não está ao vivo.

**Ideias para a próxima vez**
- Publicar a v1.1 e atualizar título/descrição, se ainda estiver pendente (conferir com o dono).
- Marcador (badge) no botão Metas quando houver novidade.
- Conferir os painéis em tela de celular (Device Simulator).
- A interface do jogo está em português, mas título e descrição são em inglês: avaliar tradução com o dono.
- Contagem regressiva do próximo evento (Hora do Ouro, baú, Golem) na tela, se ainda não houver.

## v1.0 — base atual (registrada em 2026-12-08)

- 96 pets, 10 picaretas, eventos (Hora do Ouro, baús, chefe Golem), combate PvE e indicador da próxima área.
- Título e descrição no Roblox já mostram v1.0.
