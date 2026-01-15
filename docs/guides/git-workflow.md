# 📋 Workflow Git - Apiculture Smart (Tantely)

## 🌿 Structure des branches

### Branches principales
- `main` : Code de production stable
- `develop` : Branche d'intégration pour le développement

### Branches de support
- `feature/*` : Nouvelles fonctionnalités
- `bugfix/*` : Corrections de bugs
- `hotfix/*` : Corrections urgentes pour production
- `release/*` : Préparation de nouvelles versions

## 🔄 Workflow de développement

### 1. Pour une nouvelle fonctionnalité
```bash
# Synchroniser avec develop
git checkout develop
git pull origin develop

# Créer une branche feature
git checkout -b feature/nom-fonctionnalite

# Développer et commiter régulièrement
git add .
git commit -m "feat: description de la fonctionnalité"

# Pousser la branche
git push origin feature/nom-fonctionnalite

# Créer une Pull Request vers develop
```

### 2. Pour une correction de bug
```bash
git checkout develop
git pull origin develop
git checkout -b bugfix/description-bug

# Corriger et commiter
git add .
git commit -m "fix: description du bug corrigé"

git push origin bugfix/description-bug

# Créer une Pull Request vers develop
```

### 3. Pour un hotfix (correction urgente en production)
```bash
git checkout main
git pull origin main
git checkout -b hotfix/description-urgence

# Corriger et commiter
git add .
git commit -m "hotfix: description urgente"

git push origin hotfix/description-urgence

# Créer une Pull Request vers main ET develop
```

## 📝 Format des commits

Utilisez le [Conventional Commits](https://www.conventionalcommits.org/) :

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types disponibles
- `feat:` - Nouvelle fonctionnalité
- `fix:` - Correction de bug
- `docs:` - Documentation
- `style:` - Formatage du code
- `refactor:` - Restructuration du code
- `test:` - Ajout/modification de tests
- `chore:` - Tâches de maintenance

### Exemples
```bash
git commit -m "feat(auth): ajouter authentification JWT"
git commit -m "fix(api): corriger validation des requêtes"
git commit -m "docs: mettre à jour README"
git commit -m "refactor(db): optimiser requêtes SQL"
```

## ✅ Checklist avant un Pull Request

- [ ] Code testé localement
- [ ] Tests passent (`pytest`)
- [ ] Linting OK (`flake8`)
- [ ] Branche synchronisée avec develop
- [ ] Commit messages clairs et descriptifs
- [ ] Documentation mise à jour
- [ ] Pas de secrets ou tokens dans le code

## 🔀 Fusion des Pull Requests

1. **Code Review** - Au moins 1 approbation requise
2. **CI/CD** - Les tests doivent passer
3. **Merge** - Squash or merge selon le type
4. **Suppression** - Supprimer la branche après fusion
