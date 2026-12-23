# Modifiche personali ad Aurora Glass

- **Originale di partenza:** 3.9.3 (commit `fe35873`)
- **Versione personale attuale:** 3.9.3.3
- **Patch cumulativa:** `aurora-glass-3.9.3.3.patch` (contiene tutte le versioni qui sotto)

## 3.9.3.1 — Scene rapide personalizzabili
- Nome e icona modificabili per tutte le 5 scene, da «Scene rapide → Modifica».
- Azione scelta anche per Buonanotte ed Esco di casa (luci, scena o script). Senza scelta spengono tutte le luci.
- «Configura» dell'integrazione non cancella più le personalizzazioni.
- Test: `tests/test_scenes.py`.
- File: `editor.py`, `helpers.py`, `config_flow.py`, `src/js/stanze-dispositivi.js`, `src/js/lingua.js`.

## 3.9.3.2 — Descrizione e titoli nell'editor
- Nuovo campo «Descrizione» (testo piccolo sotto il nome) per ogni scena.
- Il titolo nell'editor segue il nome mentre lo scrivi.
- Note sotto le scene senza azione.
- File: `editor.py`, `helpers.py`, `src/js/stanze-dispositivi.js`, `src/js/lingua.js`, `tests/test_scenes.py`.
- Numero di versione in `const.py` e `manifest.json`.

## 3.9.3.3 — Ordine dei pulsanti scena
- «Sposta su» / «Sposta giù» per ogni scena; l'ordine vale anche sulla plancia.
- Test del giro completo di salvataggio (descrizione e ordine).
- File: `editor.py`, `helpers.py`, `src/js/aurora-app.js`, `src/js/stanze-dispositivi.js`, `tests/test_scenes.py`, `src/tests/harness.html`.

Le immagini PNG/GIF si cambiano già da «Modifica le immagini» (nessuna modifica; restano nel singolo browser).

## Applicare la patch
    git apply --3way aurora-glass-3.9.3.3.patch
    python tools/build.py          # rigenera frontend/aurora-v3.js
    python -m pytest

Su una nuova versione dell'autore possono esserci conflitti, di sicuro possibili sul numero di versione:
vanno risolti e la base diventa la nuova versione (es. 3.9.4.1).
