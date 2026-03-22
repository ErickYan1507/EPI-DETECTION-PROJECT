# Démonstration de l'application - Système de Détection EPI

## Tableau de bord

Le **tableau de bord** est le point central de visualisation. Il agrège en temps réel tous les KPIs importants : le nombre total de personnes détectées et le taux de conformité global. On voit immédiatement la répartition des EPI – casques, gilets, lunettes, bottes – avec des compteurs mis à jour en continu. Pour une analyse plus fine, le système affiche les détections heure par heure sur les 24 heures, ce qui nous permet de voir à quel moment les non-conformités sont les plus fréquentes. Les alertes sont classées par sévérité (critique, moyen, bas), et enfin, on dispose d'un graphique cumulatif qui montre l'évolution sur les 7 derniers jours pour identifier les tendances.

---

## Unified Monitoring

Le **Unified Monitoring** est le dashboard en temps réel avec flux vidéo direct. Ce module affiche une barre de statut qui indique si le système est en ligne, hors ligne ou en alerte. Le flux caméra s'affiche en live avec un overlay des détections – les boîtes de détection apparaissent directement sur la vidéo. Chaque classe d'EPI (casque, gilet, lunettes, bottes) est détectée individuellement, et le système suit la présence journalière par zone ou par personne. Les alertes visuelles changent de couleur : rouge pour le danger, orange pour les avertissements, et vert pour une détection valide. Un tableau des détections actives en bas de l'écran se met à jour en continu pour montrer tous les événements détectés.

---

## Notifications par e-mail

Pour alerter les responsables, le **centre de notifications** gère l'envoi automatique d'e-mails. Il faut d'abord configurer l'expéditeur avec les paramètres SMTP (serveur, port, authentification TLS). On ajoute ensuite une liste de destinataires actifs qui recevront les alertes. Le système permet de scheduler des rapports – quotidiens, hebdomadaires ou mensuels – qui sont envoyés automatiquement. Quand un événement critique est détecté, un e-mail part immédiatement avec les détails. Chaque notification est enregistrée dans l'historique pour traçabilité complète, et on peut configurer des règles de filtrage pour adapter les alertes selon le type d'événement.

---

## Export PDF

L'application génère **trois types de rapports PDF**. Le premier est le rapport de détections, qui liste en détail les EPI détectés sur une période de dates choisie. Le second est le rapport d'entraînement, qui affiche les résultats du modèle machine learning – précision, recall, F1-score, etc. Le troisième est le rapport de présences quotidiennes, montrant la conformité par personne et par zone. Tous ces rapports sont téléchargeables directement depuis le dashboard, on peut les paramétrer par date et ils sont générés en format paysage pour une meilleure lisibilité lors de la lecture ou l'impression.

---

## Arduino & IoT : Feedback physique

Finalement, l'application intègre du **matériel physique** pour un retour visuel et sonore sur le terrain. Des LEDs sont contrôlées : la LED verte s'allume quand la détection est positive et la conformité est validée, la LED rouge s'allume en cas de non-conformité ou d'alerte critique, et un buzzer peut ajouter un feedback sonore. En parallèle, les capteurs IoT remontent des données en temps réel via des routes API dédiées, avec historique configurable et statistiques par capteur. Toute cette infrastructure matérielle (Arduino, MQTT, Network, Bluetooth, USB) est configurable via une interface API, avec gestion automatique des reconnexions en cas de perte de connexion. Pour le développement et les tests, une simulation TinkerCad permet de tester sans matériel physique.