# Amigo de Buesta (antes Dedo-Duro)

Jogo de festa em roda, com um aparelho só: sai a carta, a roda aponta quem é mais capaz daquilo, o mais votado paga.
Versão 3 (19/12/2026), tema delegacia. Revisão de 53 erros aplicada. Publicada; o cache do site é o `amigos-de-buesta-v5`.
Site: https://jeiksonrios.github.io/amigos-de-buesta/ · repositório `jeiksonrios/amigos-de-buesta` (separado do Dedo-Duro em 20/12/2026).
Esta é a versão com palavrão e também o original de onde sai a limpa (`..\Dedo-Duro`, gerada por `..\Dedo-Duro-Marca\montar.js`).

## Arquivos
- `index.html`: o jogo inteiro (HTML, CSS, JS e cartas). Funciona sozinho; as letras vêm do Google Fonts.
- `manifest.webmanifest`, `sw.js`, ícones: instalação e uso sem internet, só quando aberto por site https. As letras são guardadas já na primeira visita.
- `icone.svg` e `gerar_icones.py`: refaz os ícones a partir de `icone.svg`.

## O que tem
- 3 a 16 pessoas. Tocar no rosto abre o editor: pele, cabelo, cor do cabelo, barba, cor da barba, detalhes, roupa, cor da roupa, nome e sorteio. São 45 cabelos, 14 cores de cabelo e barba (3 com duas tintas), 23 barbas, 20 roupas e 17 cores de roupa.
- Detalhes: óculos, boné/chapéu/tiara, fone, brinco, pescoço e nariz, um de cada e todos juntos se quiser. Chapéu esconde o topo do cabelo e deixa aparecer o que sobra embaixo.
- Galera salva (só nesta versão): todo mundo que entra na roda fica guardado no aparelho. Saiu da roda, volta pelo botão "Galera salva" ou digitando o nome. Zerar a partida não apaga ninguém.
- Cara por link (só nesta versão): cada um monta a sua no próprio celular, toca em "Mandar essa cara" e quem abre o link recebe a pessoa na galera salva. Sem servidor: a cara vai inteira no link.
- Bonecos vivos: olham uns para os outros com desconfiança, disfarçam quando são encarados, fazem careta e reagem ao veredito. A expressão não é escolhida, o jogo troca sozinho (27 caras).
- Votação escolhida em cima de cada carta; a carta seguinte continua no modo da última. Não aparece no início, nas regras nem no menu:
  - **Secreto**: passa o aparelho; a vez abre sozinha em 3 s, então é um toque por pessoa. Empate vai para o desempate (todo mundo aponta, roleta ou pagam todos). O resultado mostra só quem levou: nenhum voto aparece, nem nos títulos do final. Antes do primeiro voto dá para voltar à carta.
  - **Apontando**: os rostos ficam na tela da carta; um toque em quem levou já dá o veredito. Tem "Empatou" e contagem 3, 2, 1 opcional.
- Veredito com Corrigir. Sem defesa ("migué"), por decisão do Jeikson.
- 255 cartas em 4 categorias, mais as escritas pela roda, e 20 leis.
- Castigo: gole de água ou refri (zero álcool) ou só zoeira. A prenda (60, com troca e cronômetro) continua no código só para a versão de vender, que não tem gole.
- Casos especiais a cada 4 a 6 cartas: pena dobrada, acareação, delação premiada (escolhe quem vai junto), lei da roda (botão "Quebrou!" soma 1 ponto).
- Partida de 15, 30, 50 cartas ou sem fim; Menu por cima da partida com som, regras, placar e Encerrar.
- Final com cartaz de procurado, um título por pessoa sem repetir, e "Mandar no grupo" (imagem do cartaz).
- Tudo salvo no aparelho, até no meio da votação. Abre o que a versão 2 salvou.

## Para quem mexer no código
- Trechos só da versão adulta ficam entre `/*18*/` e `/*fim18*/`. O `montar.js` da versão limpa (`..\Dedo-Duro-Marca`) apaga esses trechos.
- `CARAS` tem as expressões, `feicao()` desenha só olho, boca e extras, `muda()` troca a cara de um boneco na tela e `vive()` decide quem olha para quem. É só desenho: não lê voto nem placar. Com "reduzir movimento" ligado no aparelho, fica parado.
- Galera: chave `buesta-galera` (nome e visual, uma ficha por nome), separada da partida. O link é `#cara=nome.números`, na ordem de `CAMPOS`; `leCara()` confere cada número. Campo novo no visual muda a ordem e quebra link antigo: acrescentar só no fim.
- Visual de cada pessoa: formato `v:2`, explicado em cima de `full()`, que converte os dois formatos antigos. Cabelo novo entra no fim de `HAIR` e precisa de uma letra em `TIPO` (o que sobra sob o chapéu), um número em `PONTA` (onde começa a ponta colorida) e lugar em `QTD.h`. Chapéu que tampa o cabelo entra em `TAPA`.
- Detalhe de rosto só no nariz: bochecha e testa somem debaixo de barba e franja.
- Pele quase preta (`SK[9]`) só nesta versão; `clareia()` troca o contorno para barba, cabelo e boca aparecerem.
- Nome: Amigo de Buesta só aqui. Os dados salvos continuam na chave `dedo-duro-v2`, para ninguém perder a partida na mudança de endereço. O cache precisa começar com `amigos-de-buesta-`, porque os dois jogos dividem o mesmo domínio e um apagaria o do outro.
- Sem aviso de maior de 18 nas duas versões e sem o aviso do gole nesta (decisão do Jeikson, 20/12/2026).
- Tom dos textos: português do Brasil, gíria leve e engraçada, sem termo formal. Portunhol só nas palavras que o Jeikson escolheu: Se fodió, Empató esta buesta, Que fueda (sem uso desde que o migué saiu), Comienzar, Vueltar, Cabuelo, Ruepa, Pruento, Placuar, Secrueto, Buera (no lugar de "bora", em todo texto). O resto em português; palavra nova só com OK dele.
- `TX("texto")` troca o português limpo pela versão debochada, que fica na lista `ES`. A lista familiar (com portunhol) vale nas duas versões; entre as marcas 18 ficam só as trocas com palavra feia, que a versão de vender não leva.
- Contador anônimo: `CONTADOR` tem o endereço da Cloudflare; vazio, nada é enviado. Detalhes em `..\Amigo-de-Buesta-Contador\README.md`.
- Cela do veredito: `.grade` fica sempre na frente das pessoas. `mede()` põe uma barra de cada lado de cada rosto, e `maos()` desenha as mãos segurando.
- `mede()` calcula o tamanho dos rostos, dos nomes e da letra da carta em cada tela.
- Os pontos de cada caso passam por `soma()`, que registra no `log`; é isso que o Corrigir desfaz.

## Testado em 19/12/2026
Edge sem janela, com cliques de verdade: partidas de 15 nos dois modos, empate, correção, recarregar e voltar no meio, tirar pessoa,
sem fim em tela larga, dados da versão 2 e 264 telas medidas (8 tamanhos, 3, 6 e 16 pessoas com nome comprido).
Roteiros em `..\Dedo-Duro-Marca\revisao\depois` (`node testes.js`).
Falta: aparelho de verdade (S25 Ultra e tablet), com som, vibração, teclado aberto e o compartilhar do sistema.

## Teste no PC
`python -m http.server 8765` nesta pasta e abrir `http://localhost:8765`. O `?sw` no endereço liga o modo sem internet.
