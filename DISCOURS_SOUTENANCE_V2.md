# Démonstration de l'application

## Introduction

Bonjour,

Je vous présente aujourd'hui **la démonstration** de mon système de détection EPI – une application complète de surveillance des équipements de protection individuelle en entreprise. Voici les cinq composantes principales.

---

## 1. Le tableau de bord : Vue centralisée

Le **tableau de bord** agrège les données de détection et de conformité en temps réel.

### 📊 Données affichées
- **KPIs en direct** : nombre total de personnes, taux de conformité global
- **Répartition des EPI** : casques, gilets, lunettes, bottes (compteurs par type)
- **Graphiques horaires** : évolution des détections et conformité sur 24 heures
- **Alertes par sévérité** : critique, moyen, bas
- **Données cumulatives** : historique des détections (7 jours)
- **Statistiques temps réel** : dernière détection, détections de la dernière heure

---

## 2. Unified Monitoring : Dashboard temps réel

Le **Unified Monitoring** est le dashboard unifié avec flux vidéo en direct.

### 📹 Fonctionnalités
- **Status bar** : indicateur de l'état du système (online, offline, warning)
- **Flux caméra en temps réel** : avec overlay des détections
- **Détection des classes d'EPI** : casque, gilet, lunettes, bottes
- **Présence journalière** : suivi par personne et par zone
- **Alertes visuelles** : danger (rouge), warning (orange), success (vert)
- **Tableau des détections actives** : liste mis à jour en continu

---

## 3. Système de notifications par e-mail

Le **centre de notifications** gère les alertes par e-mail.

### 📧 Configuration
- **Expéditeur SMTP** : configuration avec server, port, authentification TLS
- **Destinataires** : liste des emails actifs pour recevoir les alertes
- **Rapports schedulés** : quotidiens, hebdomadaires, mensuels

### ⏰ Fonctionnalités
- **Alertes contextuelles** : envoi en direct lors d'événement critique
- **Historique** : traçabilité de chaque notification envoyée
- **Filtrage intelligent** : règles configurables par type d'alerte

---

## 4. Export PDF : Rapports et conformité

Le système génère trois types de rapports PDF.

### 📄 Rapports disponibles
- **Rapport de détections** : détail des EPI détectés sur une période (start/end date)
- **Rapport d'entraînement** : résultats du modèle ML (precision, recall, F1-score)
- **Rapport de présences** : conformité quotidienne par personne/zone

### 🔗 Points clés
- Téléchargement directement depuis le dashboard
- Paramétrage par date pour analyses périodiques
- Format landscape pour meilleure lisibilité

---

## 5. Arduino & IoT : Feedback physique

L'intégration matérielle via **Arduino et capteurs IoT**.

### 🔌 Composants physiques
- **LEDs** : 
  - LED verte = détection positive / conformité validée
  - LED rouge = non-conformité ou alerte critique
  - Buzzer = alerte sonore optionnelle
  
- **Capteurs IoT** : collecte de données via routes `/api/iot`
  - Données temps réel des capteurs
  - Historique sur configurable
  - Statistiques par capteur (min, max, moyenne)

### ⚙️ Architecture
- Configuration via `/api/physical` (Arduino, MQTT, Network, Bluetooth, USB)
- Gestion des connexions (timeout, reconnexion automatique)
- Simulation TinkerCad pour tests sans matériel

---

## Conclusion

En résumé, cette application offre une **surveillance complète et traçable** du port des EPI avec :
- Visualisation temps réel (dashboard + unified monitoring)
- Alertes actives (notifications email + LED/buzzer)
- Rapports PDF pour conformité réglementaire
- Intégration matérielle (Arduino, capteurs IoT)

Merci de votre attention.