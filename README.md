# menu-giochi

Il menù dei giochi da tavolo per gli ospiti.

Sito: https://mookie22pax.github.io/menu-giochi/

## Com'è fatto
- `giochi.json`: tutti i giochi (nome, portata, giocatori, durata, peso, autore, categorie, meccanismi, espansioni, i due testi).
- `template.html`: grafica e funzionamento della pagina (portate, colori, filtri, scheda).
- `build.py`: unisce i due e genera `index.html`, la pagina pubblicata.
- `foto/`: (in arrivo) le foto dei giochi.

## Per modificare
Modifica `giochi.json` o `template.html`, poi esegui `python3 build.py` e carica tutto.
Il sito si aggiorna da solo in un paio di minuti; l'indirizzo (e il QR) non cambiano.

## Campi di un gioco
`n` nome · `p` portata (family, party, carte, astratti, investigativi, strategia, gestionali, classici) ·
`min`/`max` giocatori · `best` numero ideale · `t` durata [min, max] · `w` peso 1–5 · `by` autore ·
`coop` collaborativo · `lang` en/es se non in italiano · `exp` espansioni · `cats` categorie · `mech` meccanismi ·
`img` foto ({"box": file scatola, "tavolo": file al tavolo} nella cartella foto/) · `y` anno della prima edizione · `tema` primo paragrafo (ambientazione) · `fai` secondo paragrafo (cosa fai).
"Duel" compare da solo quando `max` è 2.
