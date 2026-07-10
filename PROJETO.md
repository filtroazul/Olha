# era uma vez — homenagem pra ela (nome provisório)

> **Registro-mestre do projeto.** Qualquer sessão/assistente que abrir esta pasta deve
> ler este arquivo PRIMEIRO. É a fonte de verdade: conceito, roteiro, decisões, o que
> está no ar e o que falta. Última atualização: 2026-07-10 (sessão 3 — textos reais do
> Iagho aplicados com wrap automático + janelas das cenas esticadas; peça ~4:52).
>
> ## ⭐ ONDE PAROU (fim da sessão 3)
>
> O Iagho REESCREVEU os textos do canto (bloco `TXT.linha`) — agora são os textos reais
> dele, não rascunho. Eles eram bem mais longos que as janelas: 11 de 18 cortavam no meio
> da digitação e 12 estouravam a largura. Consertado assim:
>
> 1. **Wrap automático** (`wrap()` + `COR_MAXC`≈87 letras/linha no canto, `AB_MAXC`≈60 na
>    abertura, Courier = 0.6em/letra). Os `\n` manuais continuam valendo. Se um texto
>    futuro não couber na janela, sai `console.warn`.
> 2. **Knobs esticados** pra cada texto digitar inteiro + ≥2s de leitura antes do fade:
>    ROCKS_LEAD 9, GONE_LEAD 5.5, SHATTER_LEAD 14, SHARD_HOLD 7.5, WALK2_LEAD 8.5,
>    FALL_DUR 23, MAT_LEAD 8, WALK3_DUR 14, GO_LEAD 2, CLIMB_DUR 54, SEE_HOLD 8,
>    ENTER_DUR 11. `ats` dos textos: shatter-7.5, fall+15, stairs+7.5/25.5/45.
>    **DUR ≈ 292s (~4:52)** — o Iagho corta o excesso no CapCut/Canva.
> 3. **Escada**: caiu o teto de 44 degraus (`NST` agora só `Math.ceil` — com CLIMB 54s ela
>    sobe ~73 degraus e estava flutuando sem degrau). Câmera da subida `cam3Y` 0.60→0.66H
>    (cabeça não encosta mais nos textos de 5 linhas).
> 4. ⚠️ **PENDENTE — o último texto (`linha[17]`) foi salvo TRUNCADO**: terminava em
>    "...longe de tantos problemas. e f" — o "e f" era começo de frase perdida (nunca foi
>    salva no arquivo; screenshot `Downloads/ajeita2.png`). Removi o " e f"; o Iagho ficou
>    de mandar o final da frase pra completar.
> 5. Envio pro celular: MP4 1080p H.264 toca em qualquer celular; mandar no WhatsApp como
>    DOCUMENTO (não como vídeo) pra não comprimir.

## 1. O que é

Filme-homenagem do Iagho pra mulher dele, que está num momento difícil (demissão,
problemas sérios de relações em casa, carregando tudo sozinha). Continuação da série
de presentes (../encontro-de-almas, ../aquarela, ../coragem, ../viagenzinha...).

- **Produto final: MP4.** O Iagho vai levar pro Canva (ou CapCut) e colocar a música
  por cima lá (`musica.mp3` ainda não escolhida). O site NÃO precisa de áudio.
- **Formato:** 16:9, 1920×1080, canvas 2D num arquivo único `index.html`
  (mesma arquitetura do ../video-animado).
- **Export:** quando fechar, copiar/adaptar o `render_mp4.mjs` do ../video-animado
  (relógio virtual + puppeteer-core + ffmpeg; gotchas no cabeçalho do arquivo lá).

## 2. Estética (DIFERENTE do video-animado)

- **Fundo PRETO. Silhueta BRANCA.** (o inverso do video-animado)
- Ela anda sobre uma **linha branca** horizontal.
- Textos com **efeito digitação** (letra por letra, fonte de máquina de escrever,
  cursor piscando) — não é manuscrito como no video-animado.
- Line-boil a 8fps continua (tremor de desenho à mão nos traços/sprites).
- Um único palco 16:9 "contain" com letterbox, tudo clipado.

## 3. Roteiro — ⚠️ PARCIAL (definido até o estilhaço; o Iagho TEM MAIS planejado)

1. **Abertura (texto no preto)**: "foram mais de 634 cartas..." → "era uma vez." →
   o capítulo em que ela apareceu. Digitado, cartela por cartela.
2. **Cortinas + telão**: cortinas de cinema (traço branco) se abrem revelando um
   telão de cinema apagado; o telão **liga aos poucos** (flicker → estática) e a
   câmera dá um **zoom suave** até a tela preencher o quadro.
3. **Habblet** (✅ FEITA, sessão 2): dentro do telão, o "teatrinho" — a estática
   dá lugar a um quarto escuro com piso isométrico sutil; ELA (Hope.Bowman) entra
   andando de cima pra baixo, manda ":[" numa bolha estilo habbo; ELE
   (**Parker.Scoot**) entra em seguida e os dois SE VIRAM um pro outro (ele no
   lado direito) e conversam assim, de frente um pro outro. Diálogo em bolhas
   (01:07 · cabecinha · nome em negrito): ela "não aguento mais me decepcionar" /
   "cansei de me doar tanto pras pessoas" → ele "quero ouvir voce falando entao
   de uma vez pra te livrar disso" → ele em caps "OQ VOCE QUER PRA SUA VIDA?" →
   ela "quero paz, tranquilidade, ser feliz, leve e sem preocupações".
   Depois a estática volta antes do livro. Onde se conheceram NUNCA é dito
   diretamente.
4. **Transição livro**: a cena vira um papel → o papel vira página de um **livro
   folheando** → o livro para numa página e a câmera entra nela.
5. **A página da menina**: silhueta branca dela andando na linha branca,
   **estranhando o ambiente** (olha pros lados) e depois seguindo em linha reta.
   Textos digitando num canto alto da tela enquanto ela anda.
6. **As pedras**: pedras **surgem do nada nas costas dela**, uma atrás da outra,
   até ela se **curvar** e andar mais lento pelo peso.
7. **As pedras somem** aos poucos (mesmo grid invertido) e ela segue andando.
8. **O estilhaço**: a personagem **se parte em cacos/estilhaços**; os cacos
   caem e **FICAM pousados na linha** (não somem — pedido do Iagho, sessão 2).
9. **Os cacos esperam**: texto do canto passa por cima ("e por um tempo / ela
   ficou assim. / em pedaços.").
10. **Recomposição**: os cacos **voam de volta um a um e re-formam a silhueta
    dela**, e ela reaparece inteira ("só que os cacos / lembravam a forma dela. /
    e devagarinho, voltaram.").
11. **Ela volta a andar** um pouco, texto passando ("e ela voltou a andar. /
    como sempre voltava.").
12. **O buraco**: de repente um buraco se abre na linha (beiradas quebradas) e
    vem na direção dela; ela pisa e **cai**.
13. **A queda sem fim**: a câmera desce junto, a linha some lá por cima, ela cai
    solta (cabelo e saia soprados pra CIMA, braços jogados, deriva balançando) com
    risquinhos de velocidade subindo, e o texto segue passando ("mas tem dias em
    que o chão / simplesmente falta." / "e a queda parece não ter fim.").
14. **O fundo**: um chão sobe correndo, ela pousa com poeirinha e **desaba
    ajoelhada, curvada, como quem desistiu** — cabelo despencado pra frente,
    respiração miúda, sem força pra levantar ("e dessa vez / não sobrou força /
    nem pra levantar.").
15. **O menino**: um homem se **materializa dramaticamente em pé do lado dela**
    (primeiro contorno rabiscado tremido, como se estivesse sendo desenhado,
    depois o preenchimento, com fiapos subindo) e **estende a mão**. Texto
    enquanto a mão espera ("mas quando o fundo chegou, / tinha uma mão lá. /
    sem pressa. esperando ela.").
16. **Ela ergue a mão** devagar, ele segura (a mãozinha fecha) e **puxa ela pra
    cima**; os dois ficam em pé, de mãos dadas, frente a frente.
17. **Andam juntos**: ele anda com ela um pouco, de mãos dadas ("e dessa vez /
    ela não andou sozinha.").
18. **A escada**: ele **solta a mão dela** e para; uma **escada branca se
    desenha degrau por degrau** à frente; ela segue sozinha e **vai subindo**
    ("mas tem subidas / que são só dela. / e ela sobe. sempre sobe.").
19. **A câmera sobe com ela** (ele fica pra trás, pequenininho) e ela sobe por
    ~18s com TRÊS textos no caminho ("e ela subiu. / e subiu.", "cada degrau
    tinha um nome...", "e ninguém subiu por ela...").
20. **A saída**: ela PARA e vê um **vão de luz em arco no fim da escada** (luz
    no fim do túnel; a escada TERMINA nele, luz escorre pelos degraus) ("até
    que lá no fim / acendeu um clarão. / como uma saída..."). Mais texto passa.
21. **A travessia**: ela volta a subir e **atravessa a luz** ("e ela,
    finalmente, / atravessou.") — tudo clareia, com **inzoom** no clarão.
22. **O livro se fecha**: no branco, aparece o livro (tinta PRETA em fundo
    claro, o inverso do filme todo), folheia 2 páginas, a **capa fecha**, o
    livro desliza pro centro e o título **"era uma vez."** é digitado na capa.
    FIM (~3:13).

## 4. O que está NO AR (sessão 1, 2026-07-09)

`index.html` com a timeline completa até o estilhaço (~1:40), player de scrub
(espaço pausa, ←/→ ±5s, R reinicia, H esconde HUD, D debug, arrastar a barra,
`?nohud=1`), `window.__seek/__dur/__T/__t`.

- ✅ abertura digitada (4 cartelas — TEXTOS SÃO RASCUNHO MEU, o Iagho valida/edita
  no bloco `TXT` no topo do script)
- ✅ cortinas brancas se abrindo (código) + telão que liga com flicker + estática
  + zoom suave da câmera até encher o quadro
- ✅ habblet = CENA COMPLETA (sessão 2, 2026-07-10) com as prints reais recortadas:
  - sprites em `habb/` (ela_f/ld/le, ele_f/ld/le) — fundo removido por flood fill
    das bordas + limpeza de ilhas (script base no scratchpad; originais
    `eladefrente.png` etc. continuam na raiz da pasta)
  - bloco `HB` no script: tempos da cena derivados de `T.zoom`; knobs
    `HABB_DUR:20.2, HB_WALK:2.6`; textos/nicks no bloco `TXT` (habb, habbNick,
    habbHora)
  - bolhas: empurram as antigas pra cima (estilo habbo), fade perto do teto,
    rosto = crop `HEAD` do sprite _f (ela [60,26,80,80], ele [62,28,80,80])
  - ⚠️ facing conferido com o Iagho: o par que se encara é `ela_ld` (olha pra
    DIREITA) + `ele_le` (olha pra ESQUERDA) — `ele_ld` olha pra DIREITA e deixa
    o parker DE COSTAS pra ela (bug corrigido na sessão 2). `HB.turn` acontece
    logo depois que ele chega; a conversa toda é com eles de frente um pro outro
- ✅ transição livro por código (tela encolhe pra página → 3 folheadas → câmera
  entra na página) — dá pra refinar depois, ou trocar por grid se o Iagho quiser
- ✅ linha branca que se desenha + tiquinhos passando (sensação de percurso) +
  estrelinhas discretas no alto
- ✅ menina = SILHUETA DESENHADA EM CÓDIGO na estética certa (refeita na sessão 2
  a pedido do Iagho, que rejeitou o boneco de palito E a v1 "formiga"): blobs
  rabiscados com borda dupla tremida (`blobPath`/`blobDraw`), pose quantizada a
  8fps (`tq`), cabelo COMPRIDO em massa cheia ATRÁS da cabeça até a cintura
  (balança no passo/olhar, cai pra frente quando curva), tronco com busto e
  cintura, saia comprida com quadril (pouca perna de fora), pernas com IK de
  2 ossos + botinha, cabeça de perfil com nariz + franja; quando curvada,
  cabeça+cabelo CONTRA-GIRAM no pescoço (cabeça "penca") e as pedras grudam
  nas costas. ⚠️ lições da calibração: cabeça precisa de PESCOÇO (chin acima
  da linha do ombro, hy=-0.375h) e não pode projetar pra frente (hx=0.028h),
  senão vira "formiga". Grids do GPT agora são OPCIONAIS.
- 🟡 pedras = polígonos por código surgindo nas costas (pop 1 a 1, ela curva e
  desacelera; depois somem 1 a 1 e ela volta) — grid do GPT pode substituir
- ✅ estilhaço + recomposição (sessão 2): cacos voam, POUSAM na linha e ficam
  (boil parado), knobs `SHARD_HOLD:6.5, REBUILD_DUR:3.2`; depois voam de volta
  com stagger (`T.rebuild`) pros alvos `bx/by` dentro da silhueta e a menina
  reaparece em `T.formed`; textos novos = linha[4] e linha[5] do bloco TXT
- ✅ volta a andar + buraco + queda sem fim (sessão 2): knobs `WALK2_LEAD,
  WALK2_DUR, HOLE_LEAD, FALL_DUR`; o buraco é um vão na linha na posição-mundo
  `HOLE_OFF=walkOff(T.fall)` (chega nos pés dela exatamente em `T.fall`);
  a queda usa câmera virtual (`camY` dentro de `drawPage`) que desce junto,
  `drawFalling` desenha ela solta no ar (cabelo/saia pra cima, flutter 8fps),
  risquinhos de velocidade sobem em parallax; textos = linha[6..8].
  ⚠️ a caminhada é retomada via termo `again` dentro de `spdF` (integral
  OFFTAB já cobre tudo — não mexer em spdF sem lembrar que o buraco depende
  de `walkOff(T.fall)`)
- ✅ o fundo + a mão + o levantar (sessão 2): knobs `MAT_LEAD, MAT_DUR,
  HAND_HOLD, REACH_DUR, RISE_DUR, END2`; o chão do fundo assenta EXATAMENTE
  em `LINE_Y` (settle de câmera 0.12H); `drawHer2` é um rig paramétrico
  q=0 ajoelhada → q=1 em pé (pousa em q=0.5 e desaba; `T.rise` sobe de vez),
  braço com `reach` até `herHandPt` (ponto onde as mãos se encontram, sobe
  um pouco quando ela levanta); `drawMan` materializa com strokeA (contorno
  primeiro) → fillA + flicker 8fps + fiapos; a mãozinha dele "fecha" (cresce)
  quando ela segura.
- ✅ andam juntos + escada (sessão 2): knobs `WALK3_LEAD, WALK3_DUR, GO_LEAD,
  GO_DUR, CLIMB_DUR`; depois de `T.walk3` ELA volta a ser desenhada pelo
  `drawGirl` (com params novos `ox,oy,handAbs` — handAbs desenha o braço
  segurando um ponto absoluto = `herHandPt`); o passo dela é alimentado pelo
  termo `three` no `spdF` (fatores 0.24/0.64/0.76 calibrados pra velocidade
  em tela não deslizar); ele anda junto com gait próprio (`g3/ph3` no
  `drawMan`), vira o rosto pra frente em `T.walk3` e solta a mão em
  `T.release`; a ESCADA (base em GIRL_X+0.20W, degraus 0.058W×0.052H) se
  desenha degrau por degrau e a subida dela é o mesmo diagonal (0.058W/0.052H
  por 0.9s) — mexer num tem que mexer no outro.
- ✅ câmera da subida + clarão + travessia + livro final (sessão 2): knobs
  `CLIMB_DUR:10, SEE_HOLD, ENTER_DUR, BOOK2_DUR`; a distância de subida agora
  vem de `walkOff(t)-WO_STAIRS` (integra o spdF, então a PAUSA no clarão em
  `T.see` e a retomada em `T.enter` param/andam as pernas E a posição juntas);
  câmera = `cam3X/cam3Y` (translate no drawPage inteiro; corner text fica fora);
  a SAÍDA é um portal em arco na posição-mundo `LX/LYB/LY` (base no nível do
  degrau que ela alcança em `T.into`; a escada é cortada em `NST` degraus pra
  TERMINAR nele; luz escorre escada abaixo em gradiente elíptico); inzoom =
  scale 1→4.2 ancorado no centro do vão + overlay branco;
  `drawBookClose` = livro em TINTA PRETA no fundo claro que folheia, fecha,
  desliza pro centro e digita "era uma vez." na capa. FIM ~3:21 (DUR=201s).
- ✅ textos do canto digitando durante a caminhada (RASCUNHO, validar com o Iagho)

## 5. Textos (bloco `TXT` no topo do script — TODOS rascunho a validar)

Regras da casa: minúsculo, informal, alusão sutil (nunca direto), **NUNCA travessão**.
A abertura parte da frase do Iagho: "foram mais de 634 cartas, homenagens. então eu
já posso dizer como nos contos de fadas que... era uma vez...".

## 6. Assets pendentes

| o quê | status |
|---|---|
| prints do dia no Habblet | ✅ chegaram e já estão na cena (`habb/`) |
| grids GPT (menina anda / olha / pedras / estilhaço) | 🔴 prompts prontos em `prompts-grids.md` |
| musica.mp3 | o Iagho escolhe (entra só na edição final, não no site) |

Fatiador pros grids (fundo PRETO → transparente): **`slice_bw.py`**
(`python slice_bw.py grid.png saida.png COLS ROWS [THR=30] [INSET=0]`).
Se a figura "escorregar" entre células, re-registrar por bbox (padrão do
../video-animado — scripts de referência lá).

## 7. Gotchas herdados do ../video-animado (valem aqui)

- Chrome do agent-browser **cacheia `file://`**: abrir sempre com `?v=N` e conferir
  com `eval "document.scripts[0].text.includes('<trecho novo>')"`.
- Depois de `close --all`, o 1º `open` cai em about:blank — **double-open**.
- Pausar ANTES de screenshot:
  `window.dispatchEvent(new KeyboardEvent('keydown',{key:' ',bubbles:true}))`
  (despachar na **window**, não no document) e então `window.__seek(s)`.
- Checar sintaxe: extrair o `<script>` e `node --check`.
- Jeito de trabalhar com o Iagho: **de pouco em pouco**, um passo por vez,
  cardápio de opções com números, verificação visual com screenshot SEMPRE.
- NUNCA acelerar em edição de vídeo (boil 8fps vira ghost) — pacing nos knobs.

## 8. Próximos passos

1. ✅ textos do canto validados (sessão 3 — são os do Iagho agora). FALTA: o final da
   frase do último texto (`linha[17]`, ver "ONDE PAROU") e ele conferir o pacing novo.
2. Iagho define se ainda quer mexer no roteiro/habblet (dá pra somar falas em `TXT.habb`).
3. (opcional) grids GPT da menina (`prompts-grids.md`) se o Iagho quiser upgrade —
   a versão em código já está na estética (cabelo longo, 8fps, rabiscada).
4. No fim: adaptar `render_mp4.mjs` e exportar o MP4 pro Canva.
