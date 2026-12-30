# AMES PDS Project Report: University Examination Result Analysis

**Institution:** PES University  
**Program:** M.Tech in Data Science and Artificial Intelligence (Semester 1)  
**Subjects:** Applied Mathematics & Engineering Statistics (AMES) & Programming for Data Science (PDS)  
**Team Members:** Anusha Bhambore, Bhuvan S  

---

## 1. Project Overview & Modular Architecture
This project conducts a comprehensive statistical, probabilistic, visual, and linear-algebraic investigation of secondary school examination results across Mathematics and Portuguese courses. All analytical logic is decoupled into six reusable Python modules inside the `modules/` directory, orchestrated by a clean Jupyter Notebook (`notebooks/Student_Performance_Modular.ipynb`).

```text
AMES-PDS_Project/
├── data/
│   ├── student-mat.csv                         # Mathematics dataset (395 students, 33 attributes)
│   └── student-por.csv                         # Portuguese dataset (649 students, 33 attributes)
├── modules/
│   ├── __init__.py
│   ├── m1_data_loader.py                       # Data loading, performance classification & student merging
│   ├── m2_descriptive_stats.py                 # Central tendency, dispersion, skewness & IQR outliers
│   ├── m3_visualizations.py                    # Histograms, boxplots, factor bars, trends, heatmaps & PCA plots
│   ├── m4_probability.py                       # Basic/marginal probabilities, conditional odds & Bayes' theorem
│   ├── m5_inferential_stats.py                 # 95% confidence intervals, t/z/chi-square tests & one-way ANOVA
│   ├── m6_linear_algebra_pca.py                # Matrix setup, mean-centering, eigen-decomposition & PCA
│   └── build_modular_notebook.py               # Automated notebook builder script
├── figures/                                    # Auto-exported high-resolution PNG charts & HTML plots
├── notebooks/
│   └── Student_Performance_Modular.ipynb       # Executed main analysis notebook
├── uploads/
│   └── AMES-PDS_Project.ipynb                  # Original exploratory notebook backup
├── AMES_PDS_Project_Report.pdf                 # Formal college project report with cover page & figures
└── README.md                                   # Project setup, documentation & key findings

2. Dataset Description

• Source: UCI Machine Learning Repository — Student Performance Dataset (Cortez & Silva, 2008).
• Individual Cohorts: student-mat.csv (395 observations, 33 variables) and student-por.csv (649 observations, 33 variables), collected from two Portuguese secondary schools: Gabriel Pereira (GP) and Mousinho da Silveira (MS).
• Paired Cohort (df_merged): Merging both files on 13 unchanging demographic and family attributes isolates 382 common students enrolled in both subjects during the same academic year.
• Target Scale: Grades G1 (1st period), G2 (2nd period), and G3 (final year grade) are scored on a 0–20 scale, where 10 is the official passing threshold.

3. Requirements & How to Run the Project


Software Requirements

• Python 3.9+
• Required libraries: pandas, numpy, matplotlib, seaborn, scipy, statsmodels, scikit-learn, plotly, nbformat, fpdf2

Installation & Execution

1. Install dependencies:bash
pip install pandas numpy matplotlib seaborn scipy statsmodels scikit-learn plotly nbformat fpdf2
Use code with caution.
2. Run from the project root directory (AMES-PDS_Project/):bash
jupyter notebook notebooks/AMES-PDS_Project.ipynb
Use code with caution.
3. Executing the notebook automatically imports all six modules from modules/, runs every statistical test and matrix decomposition, renders all visualizations inline, and exports high-resolution PNG figures into figures/.

4. Summary of Final Key Findings

1. Subject Difficulty & Consistency: Portuguese achieves a significantly higher pass rate (84.6%, 95% CI [81.8%, 87.4%]) and higher mean final grade (11.91, Variance 10.44) than Mathematics (67.1% pass rate, 95% CI [62.5%, 71.7%]; Mean 10.42, Variance 20.99), confirmed by a Two-Proportion Z-Test (z = 6.618, p = 3.65e-11).
2. Paired Within-Student Comparison (df_merged): Among the 382 dual-enrolled students, 65.2% score higher in Portuguese—averaging +2.13 points higher than Math (Paired T-Test: t = 9.977, p = 5.56e-21), with a moderate cross-subject correlation (r = 0.48).
3. Past Class Failures Are the #1 Risk Factor: Chi-Square tests confirm strong dependence between prior failures and failing the current course (p < 1e-9). Prior failures cut passing odds roughly in half (75.0% → 37.3% in Math; 90.7% → 51.0% in Portuguese).
4. Bayes' Theorem Diagnostic Insight: Given a student failed the final exam, the posterior probability that they had prior class failures is 49.0% in Portuguese (nearly half are repeat strugglers needing early remedial tutoring) vs. 40.0% in Math (meaning 60.0% of failing Math students entered with zero prior failures and suffered sudden mid-year or final-exam drop-offs).
5. Statistical Significance vs. Practical Relevance (ANOVA): Weekly study time (5+ hours) is statistically significant with a Medium effect size in Portuguese (F = 15.876, p < 0.0001, η² = 6.9%) but not statistically significant in Math (p = 0.1607, η² = 1.3%). Parental education (Medu) is significant in both subjects (η² = 5.9%–6.3%).
6. Matrix Decomposition & PCA: Standardizing and decomposing the 10 core features confirms 6 principal components preserve 87.08% (Math) and 87.91% (Portuguese) of total variance across three interpretable axes: Academic Performance (PC1), Socioeconomic Background (PC2), and Attendance & Maturity (PC3).

