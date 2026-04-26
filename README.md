# Acquario AI

Progetto personale per monitorare il mio acquario con Raspberry Pi 3 e Tapo C220.

## Scopo
L'obiettivo è acquisire immagini periodiche dell'acquario, salvare uno storico locale e calcolare metriche semplici come attività visiva, variazione della scena e, in una fase successiva, indicatori legati a piante e comportamento dei pesci.

## Hardware
- Raspberry Pi 3
- MicroSD 32 GB
- Tapo C220
- Monitor e tastiera per setup iniziale

## Struttura progetto
- `docs/` → documentazione e note
- `scripts/` → script Python
- `data/snapshots/` → immagini catturate
- `data/exports/` → esportazioni CSV/report
- `data/acquario.db` → database SQLite
- `logs/` → log di esecuzione
- `config/` → configurazioni camera e parametri
- `tmp/` → file temporanei

## Stato attuale
- [x] Raspberry avviato
- [x] Workspace creato
- [x] Cartelle e file base creati
- [ ] SSH verificato da PC
- [ ] Tapo configurata
- [ ] RTSP testato dal Raspberry
- [ ] Primo script snapshot creato
- [ ] Database metriche inizializzato

## File importanti
- `config/camera.env` → configurazione camera
- `config/settings.json` → impostazioni progetto
- `docs/setup-raspberry.md` → note setup Raspberry
- `docs/setup-tapo.md` → note setup Tapo
- `docs/note.md` → idee e appunti

## Prossimi passi
1. Compilare `config/camera.env`
2. Configurare la Tapo C220
3. Testare lo stream RTSP
4. Creare `scripts/snapshot.py`
5. Salvare il primo snapshot in `data/snapshots/`
6. Salvare metriche in `data/acquario.db`

## Note
Questo progetto è pensato per partire in modo semplice e crescere nel tempo: prima snapshot e raccolta dati, poi analisi, alert e dashboard.
