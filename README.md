# NJA-GPT : Assistant Expert en Data Science & Deep Learning (Local IA)

**NJA-GPT** est un agent conversationnel local conçu pour accompagner les développeurs et data scientists dans la conception d'architectures de réseaux de neurones et l'analyse de données complexes. Contrairement aux modèles généralistes, cet agent intègre une couche de rigueur méthodologique pour éviter les erreurs critiques de modélisation.

##  Vision du Projet
L'objectif de **NJA-GPT** est de fournir un environnement de développement assisté par IA qui soit :
1. **Confidentiel :** Fonctionne à 100% en local via Ollama (aucune donnée envoyée sur le cloud).
2. **Expert :** Spécialisé en PyTorch, TensorFlow et Scikit-Learn.
3. **Pédagogue :** Agit comme un mentor en expliquant les choix d'hyperparamètres et de prétraitement.

##  Caractéristiques Techniques
- **Prévention du Data Leakage :** L'agent impose une séparation stricte entre les phases de `fit` (entraînement) et de `transform` (test) lors de la normalisation des données.
- **Deep Learning Natif :** Génération de classes `nn.Module` PyTorch structurées et optimisées.
- **Interface GUI :** Application Windows native développée avec Tkinter et compilée en `.exe`.
- **Polyvalence :** Capable de basculer entre un mode "Développeur Python" (scripts système, automatisation) et un mode "Expert Data Science".

##  Stack Technique
- **LLM Engine :** [Ollama](https://ollama.ai/) (Modèle Phi-3 avec Modelfile personnalisé).
- **Langages :** Python 3.13.
- **Frameworks :** PyTorch, Scikit-Learn, Pandas, Numpy.
- **Visualisation :** Matplotlib, Seaborn.
- **Distribution :** PyInstaller.

##  Installation & Configuration

### 1. Configuration de l'IA (Ollama)
Assurez-vous qu'Ollama est installé, puis créez l'agent expert :
```bash
ollama create ds-agent -f Expert_DS.modelfile