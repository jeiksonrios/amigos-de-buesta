# Dedo-Duro

Jogo de festa em roda, com um aparelho só: sai a carta, todos votam em quem é mais capaz daquilo, o mais votado paga.
Versão 2 (19/12/2026), tema delegacia.
Site: https://jeiksonrios.github.io/dedo-duro/ · repositório `jeiksonrios/dedo-duro`.

## Arquivos
- `index.html`: o jogo inteiro (HTML, CSS, JS e cartas). Funciona sozinho; as letras vêm do Google Fonts.
- `manifest.webmanifest`, `sw.js`, ícones: instalação e uso sem internet, só quando aberto por site https.
- `icone.svg` e `gerar_icones.py`: refaz os ícones a partir de `icone.svg`.

## O que tem
- 3 a 16 pessoas; cada uma vira um suspeito desenhado (tocar na cara troca o visual).
- 243 cartas em 4 categorias, mais cartas escritas pela roda.
- Votação secreta (passa o aparelho, com desfazer) ou aberta (3, 2, 1).
- Castigo: gole, prenda (32) ou só zoeira. Defesa de 15 segundos.
- Casos especiais a cada 4 a 6 cartas: pena dobrada, acareação, delação premiada, lei da roda.
- Partida de 15, 30, 50 cartas ou sem fim; final com cartaz de procurado e um título por pessoa.
- Tablet deitado: carta e placar lado a lado. Progresso salvo no aparelho.

## Testado em 19/12/2026
Navegador do PC em 375x812, 800x1280 e 1280x800: partida completa de 15, acareação, lei, votação aberta, desfazer,
tirar pessoa no meio, botão voltar, arrastar carta. Sem internet: Edge.
Falta: aparelho de verdade (S25 Ultra e tablet), com som e vibração.

## Teste no PC
`python -m http.server 8765` nesta pasta e abrir `http://localhost:8765`. O `?sw` no endereço liga o modo sem internet.
