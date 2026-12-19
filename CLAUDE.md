# Dedo-Duro — jogo de festa pra celular

Jogo original de votar qual amigo da roda combina com cada carta (estilo "quem é o amigo de merda"). Pass-and-play: um celular só passando na roda.

## Estado atual
- Arquivo único: `index.html` (HTML + CSS + JS, sem dependências, funciona offline).
- 243 cartas originais em 4 categorias: leve, amigo traíra, vergonha, picante (picante desligável no menu).
- Revisão de cartas já feita (cortes de ideias repetidas e reescritas).
- Fluxo: cadastra nomes > carta > votação secreta (passa o celular) ou aberta (3, 2, 1) > mais votado paga gole/prenda/zoeira > ranking final com pódio.
- Visual: tema escuro de festa, carta grande que vira, cor por categoria, cor por jogador, coroa pro mais votado.
- Vibração (navigator.vibrate) e som, ambos desligáveis no menu. A vibração pode não funcionar dentro do app do Claude no Android; abrindo no Chrome deve funcionar.
- Baralho não repete até acabar; o jogo salva o progresso (localStorage).

## Regras de conteúdo das cartas
- Tudo original: não copiar cartas, nome ou arte de jogos comerciais (ex.: "Amigos de Merda").
- Picante = malícia e constrangimento, sem sexo explícito.
- Sem atacar raça, religião, gênero, orientação ou deficiência; nada com menores.
- Português do Brasil, frases curtas, que gerem votação e discussão.

## Próximos passos
1. Versão tablet (Galaxy Tab S10): layout horizontal, carta e placar lado a lado. Mesmas cartas e lógica.
2. Testar no celular de verdade (Galaxy S25 Ultra) e ajustar o que ficar ruim.

## Como testar no PC
Abrir `index.html` no navegador e usar o modo celular do DevTools (F12 > Ctrl+Shift+M).
