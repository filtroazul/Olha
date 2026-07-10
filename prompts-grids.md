# prompts — grids da personagem (GPT-image)

estética DESTE projeto: **silhueta BRANCA rabiscada sobre fundo PRETO PURO**
(o inverso do ../video-animado). fatiar com:
`python slice_bw.py <grid>.png <saida>.png COLS ROWS [THR=30]`

## regras de ouro (herdadas do video-animado, adaptadas)

- gerar TODOS os grids **na mesma conversa** do GPT (a primeira imagem boa vira âncora
  de estilo; anexar ela nos prompts seguintes: "same technique as the attached reference").
- **fundo PRETO PURO (#000)**, sem cinza, sem cor, sem texto, sem molduras, sem números,
  sem linhas de grade, sem chão (a linha do chão é do código).
- figura SEMPRE do mesmo tamanho e posição em toda célula (registro fixo).
- se escorregar entre células, me chamar — re-registro por bbox (padrão do video-animado).
- ⚠️ decidir com o Iagho ANTES do §0: o visual dela (cabelo preso/solto, vestido/calça,
  proporção). depois disso NÃO muda mais.

## âncora de estilo (cola no começo de TODO prompt)

> Create ONE image: a grid of N equal panels (N columns x M rows), PURE BLACK
> background (#000000), no gaps, no borders, no panel lines, no numbers, no text.
> Every panel shows THE SAME character at the same size and position: a young woman
> drawn as a solid WHITE scribbled ink silhouette, loose tremulous hand-drawn
> linework, like an old hand-drawn animation frame. Solid white fill, rough sketchy
> edges, no gray tones, no color, no background elements, no floor.

## §0 — ref da personagem (3×1, boil parado)

3 painéis, MESMA pose em pé de perfil olhando pra DIREITA, redesenhada levemente
diferente em cada painel (frames de boil). essa imagem vira a âncora anexada em tudo.
fatiar: `python slice_bw.py ref_grid.png menina_ref.png 3 1`

## §1 — andando (4×3 = 12 frames, ciclo de caminhada)

12 painéis = um ciclo completo de caminhada de perfil pra DIREITA, com passos de
verdade (contato, passagem com pés juntos, impulso — como o andandogrid12 do
video-animado). pedir tabela de poses no prompt:
f0 contato pé direito à frente → f3 passagem (pés juntos, corpo sobe) → f6 contato
pé esquerdo à frente → f9 passagem → volta ao f0.
fatiar: `python slice_bw.py andandogrid.png menina_anda.png 4 3`

## §2 — olhando em volta / estranhando (4×3 = 12 frames)

parada em pé, curiosa e desconfiada: f0-2 neutra → f3-5 vira a cabeça pra ESQUERDA
(corpo levemente junto) → f6-8 vira pra DIREITA → f9-11 volta ao centro, ombros
soltando. movimento SÓ de cabeça/ombros, pés plantados no mesmo lugar.
fatiar: `python slice_bw.py olhandogrid.png menina_olha.png 4 3`

## §3 — as pedras nas costas (DECIDIR COM O IAGHO — 2 opções)

**opção A (ideia original dele, 1 grid):** 4×3 = 12 frames dela ANDANDO enquanto
pedras brancas rabiscadas vão surgindo empilhadas nas costas, uma por frame, e ela
se curva progressivamente (f0 ereta sem pedra → f11 bem curvada com a pilha).
prós: fiel à ideia; contras: mistura ciclo de andar com progressão (o loop não fecha).

**opção B (recomendada tecnicamente, 2 pedidos menores):**
- §3a: grid 4×3 do ciclo de caminhada CURVADA (mesma tabela do §1, mas coluna
  vertebral arqueada, cabeça baixa, braços caídos) → o código faz o blend
  ereta→curvada conforme as pedras chegam;
- §3b: grid 3×3 = 3 pedras diferentes × 3 frames de boil cada (pedra rabiscada
  branca isolada no preto) → o código empilha, faz o pop de surgir e o sumiço
  invertido (hoje já existe um placeholder disso por código).

## §4 — o estilhaço (4×3 = 12 frames)

ela parada de perfil pra DIREITA: f0-1 inteira → f2-3 rachaduras PRETAS finas
aparecem cortando a silhueta branca (como porcelana) → f4-6 os pedaços se separam
no lugar (gaps abrindo) → f7-9 os cacos voam/expandem pra fora → f10-11 só
fragmentos pequenos se dispersando. sempre centrado, mesmo enquadramento.
fatiar: `python slice_bw.py estilhacogrid.png menina_estilhaca.png 4 3`
(o código complementa com cacos por código pra encher o movimento)

## §5 — habblet (🔴 AGUARDANDO AS PRINTS DO IAGHO)

quando as prints chegarem: gerar imagens imitando a estética/poses dos personagens
Habbo/Habblet DAQUELE DIA (roupas, cores, cenário da print) pra montar a cena do
telão com o jogo de frases. definir junto: quantos quadros, se é slideshow ou
sprites, e como entra o balão/frase dela sobre ser leve e feliz.
