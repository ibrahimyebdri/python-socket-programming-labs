# Laboratoire de programmation de sockets Python

Ce dépôt rassemble plusieurs implémentations Python de communication réseau locale. Il présente progressivement des échanges client-serveur en TCP et UDP, puis une interface graphique légère de messagerie UDP construite avec Tkinter.

| Module | Protocole | Objectif |
|---|---|---|
| `tcp/` | TCP | Illustrer la connexion, l’acceptation de clients et les échanges bidirectionnels de base |
| `udp/` | UDP | Mettre en œuvre des datagrammes, des délais d’attente et des réponses sans connexion persistante |
| `advanced/` | UDP + Tkinter | Fournir un client graphique avec réception asynchrone et fermeture propre des ressources |

> Les exemples sont destinés à des exécutions locales ou à un réseau de test maîtrisé. Ils ne constituent pas un protocole sécurisé pour un déploiement de production.

## Prérequis

Le projet requiert Python 3 et n’utilise aucune dépendance externe. Tkinter est nécessaire pour le client graphique ; il est fourni avec la plupart des installations Python de bureau.

## Lancer les démonstrations

Les scripts sont configurés pour des tests locaux avec `127.0.0.1`. Démarrez le serveur avant le client.

### Exemple TCP

```bash
python tcp/server_basic.py
python tcp/client_basic.py
```

### Exemple UDP

```bash
python udp/server_datagram.py
python udp/client_datagram.py
```

### Client graphique UDP

```bash
python advanced/server.py
python advanced/client.py
```

Le client graphique permet de définir l’hôte et le port, d’envoyer des messages et de recevoir les datagrammes dans une zone de conversation. Les paramètres par défaut ciblent l’environnement local.

## Arborescence

```text
.
├── README.md
├── advanced/
│   ├── client.py
│   └── server.py
├── tcp/
│   ├── client_basic.py
│   ├── client_mesh.py
│   ├── server_basic.py
│   └── server_mesh.py
└── udp/
    ├── client_datagram.py
    └── server_datagram.py
```

## Compétences mises en œuvre

Cette réalisation couvre les sockets TCP et UDP, l’écoute de connexions, la gestion de datagrammes, les délais d’attente, le parallélisme léger avec `threading` et la création d’une interface réseau événementielle avec Tkinter. Le contenu a été vérifié avant publication : aucun secret, identifiant ou donnée personnelle n’est inclus.
