# 🎙️ SmartDictaphone — dictaphone en Python (démo)

Petit projet d'apprentissage : la **simulation** d'un dictaphone en ligne de commande, écrite en Python.
C'est la première étape d'un projet plus large : un dictaphone « fait maison » qui enregistrera de l'audio, le transcrira en français et en fera un résumé.

> ⚠️ Version démo : l'enregistrement est **simulé** (aucun son n'est capté). Le programme gère le menu, les durées et la liste des fichiers `recording_N.wav`.

## Fonctionnalités

| Menu | Action |
|------|--------|
| 1 | Démarrer un enregistrement (durée en secondes) |
| 2 | Arrêter l'enregistrement |
| 3 | Quitter |
| 4 | Lister les enregistrements |
| 5 | Supprimer un enregistrement |

Les saisies invalides (texte au lieu d'un nombre, durée ≤ 0, numéro hors liste) sont gérées sans planter le programme.

## Lancer la démo

Aucune bibliothèque à installer, Python 3 suffit :

```bash
python3 dictaphone.py
```

## Exemple

```text
Welcome to SmartDictaphone

--- Menu ---
1. Start recording
...
Choose an action (1, 2, 3, 4 or 5): 1
Enter duration in seconds: 3
Status: recording is ON.
Recording recording_1.wav for 3 second(s)...
Status: recording is OFF. Saved: recording_1.wav
```

## Notions Python utilisées

- Variables et listes (`recordings`)
- Fonctions avec paramètres et valeur de retour
- Boucle `while` et menu avec `if / elif / else`
- Gestion des erreurs avec `try / except ValueError`
- `enumerate()` et f-strings
- Module `time` (`time.sleep`)

## Prochaines étapes

- [ ] Enregistrer un vrai son depuis le micro (`sounddevice` + `wave`)
- [ ] Transcription en français
- [ ] Résumé automatique de l'enregistrement
