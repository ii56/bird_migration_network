# Bird Migration Probability Prediction using Machine Learning

## Overview
This project applies machine learning to predict the **probability of bird migration occurrence** based on temporal and coarse geographic features. Instead of treating migration as a rule-based process, migration is modeled as a probabilistic phenomenon driven primarily by seasonality and duration.

The final model outputs a probability indicating how likely migration is to occur under given timing and regional conditions, serving as a decision-support tool for ecological analysis.

---

## Dataset
The project uses a global bird migration network dataset derived from published ecological research. The dataset contains migration timing, geographic context, and taxonomic information for migratory bird species worldwide.

To ensure scientific validity and avoid trivial or rule-based prediction, only **temporal** and **coarse geographic** features are used in modeling.

Dataset location:
data/Bird_migration_dataset.xls


The full dataset citation is provided in the **Dataset Source and Citation** section below.

---

## Methodology
The project follows a complete, leakage-free machine learning pipeline:

1. Data cleaning and preprocessing  
2. Exploratory data analysis (seasonality and geographic patterns)  
3. Feature engineering with temporal encoding  
4. Baseline modeling using logistic regression  
5. Advanced modeling using gradient boosting  
6. Model comparison and interpretation  
7. Deployment as an interactive usage demo  

---

## Models and Performance

| Model | Accuracy | ROC-AUC |
|-----|----------|---------|
| Logistic Regression (Baseline) | ~0.74 | ~0.77 |
| Gradient Boosting (Final Model) | ~0.78 | ~0.84 |

Gradient boosting was selected as the final model due to improved predictive performance and its ability to capture non-linear seasonal interactions.

---

## Key Insights
- Bird migration occurrence is strongly seasonal
- Migration duration and timing are the most influential predictors
- Coarse geographic context provides secondary but meaningful information
- Non-linear models outperform linear baselines for this task

---

## Model Usage
The trained gradient boosting model is deployed as a standalone Python application that allows users to input migration timing and geographic context and receive a predicted migration probability.

### Run the usage demo:
```bash
python usage/migration_probability_app.py

---

## Dataset Source and Citation

The dataset used in this project is publicly available and was obtained from
Figshare:

**A global dataset of directional migration networks of migratory birds**

The dataset provides structured information on migration timing, geographic context, and migration routes for migratory bird species worldwide.

**Citation:**

Li, X., Hu, G., Xu, W., et al. (2024).  *A global dataset of directional migration networks of migratory birds*.  
Figshare.  
https://doi.org/10.6084/m9.figshare.26162269

The dataset is used strictly for educational and research purposes in this project.

---

## Author
**Ibaan Ibrahim**
Interests: Ecological modeling, environmental data science, scientific ML
Currently pursuing a degree in AI in Asia pacific University in Malaysia
Email: ibaanibrahim123098@gmail.com