# Rotina diaria: 3 videos TikTok do jogo "NOOB vs 999.999X MINER" (Roblox)

Conta TikTok: RobloxGames, ligada ao Metricool (blogId 8693016, fuso America/Cuiaba, UTC-04:00).
Idioma da legenda do post e das legendas no video: portugues. Narracao do video: ingles (voz sintetica, por isso tiktokData.isAigc=true).
Publicacao automatica (draft=false), sem aprovacao do dono. Postar 1 video por dia, sempre as 18:00, no primeiro dia livre da fila (conferir getScheduledPosts); manter a fila com pelo menos 21 dias a frente. Nunca 2 videos no mesmo dia.

## Passos
1. Studio: mcp__remote-devices__Roblox_Studio__list_roblox_studios -> pegar o id (muda quando o Studio reinicia). Se nao houver tools remote-devices, avisar o dono (PC desligado / app fechado) e PARAR sem postar nada.
2. Escolher 3 temas diferentes (nao repetir os 3 ultimos; ver lista em videos/ do repo): pets (96 especies, raridades Comum..Lendario, 6 engracadas: Pato de Borracha, Coxinha Chef, Galinha Mineradora, Capivara, Pizza Voadora, Dino Boia), picaretas (10 tiers), eventos (Hora do Ouro, Baus, Chefe Golem Colossal), areas/minerios (8 areas, Pedra->Obsidiana), dicas (HUD, indicador de proxima area, rebirth, troca com amigos), gameplay minerando.
3. Gravar: start_stop_play(true) -> Play. SEGURANCA: SistemaSalvamento ja nao grava no Studio (RunService:IsStudio()), mesmo assim ao terminar destruir p.leaderstats no Server e parar o Play.
   - Cena montada com execute_luau (Server cria cenario/pets/picaretas em workspace.PalcoX; Client controla camera com RunService:BindToRenderStep, ScreenGuis desativadas quando o foco for o modelo). StreamingEnabled=true: personagem ancorado perto (<=45 studs) para a cena carregar.
   - Forcar evento: Server `workspace:SetAttribute("ForcarEvento","ouro"|"baus"|"chefe")`.
   - Mineracao automatica: Client dispara `ReplicatedStorage.EventosMineracao.MinerarEvento:FireServer(minerio)` repetidamente (ver exemplo no video 3).
   - Gravar: video_capture(is_start=true, datamodel_type="Client") ... video_capture(false) -> devolve caminho (traga o arquivo com device_stage_files ANTES de parar o Play: as gravacoes somem depois) C:\Users\danie\AppData\Local\Roblox\tmp-capture-storage\mcp\<GUID>\wob-*.mp4. 10-20 s por video, 1 tema por video.
   - Trazer: device_stage_files(paths=[caminho]) -> /mnt/user-data/uploads/mcp/<GUID>/wob-*.mp4. (A pasta ...\tmp-capture-storage\mcp ja teve acesso concedido; se falhar, device_request_folder_access.)
4. Montar (o nome do jogo + "Procure no Roblox!" aparece no topo durante todo o video): escrever roteiro.json (ver automacao/montar.py, 4-6 linhas curtas, en+pt) e `python3 automacao/montar.py roteiro.json` -> mp4 1080x1920 com musica, narracao e legendas. Conferir 1 frame (ffmpeg -ss 5 -frames:v 1) com Read: HUD visivel, legenda legivel, nada quebrado. Se a gravacao estiver ruim (tela branca/camera tapada), regravar.
5. Publicar arquivos: copiar para videos/AAAA-MM-DD-tema.mp4 neste repo (danieldotiktoke-design/videos-jogo, publico), commit + push em main (add_repo access=push se necessario; clone raso). URL: https://raw.githubusercontent.com/danieldotiktoke-design/videos-jogo/main/videos/<arquivo>
6. Agendar: createScheduledPost (blogId 8693016) com info {autoPublish:true, draft:false, providers:[{network:"tiktok"}], media:[URL raw], text: legenda PT curta + link do jogo (https://www.roblox.com/games/97512876316082) + 5-6 hashtags (#roblox #robloxbrasil #robloxgames #simulador ...), publicationDate:{dateTime, timezone:"America/Cuiaba"}, tiktokData:{privacyOption:"PUBLIC_TO_EVERYONE", title, isAigc:true}}. Verificar com getScheduledPosts.
7. Terminar: Play parado, resumo curto ao dono (temas, horarios, links do planner).

## Regras
- Nao inventar recursos que o jogo nao tem. Mostrar so o que foi verificado na gravacao.
- Nao postar se a gravacao falhar: avisar o dono.
- Nunca usar musica/audio de terceiros. Nunca incluir dados pessoais.
