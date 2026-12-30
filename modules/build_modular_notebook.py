import os
import nbformat as nbf

os.makedirs('notebooks', exist_ok=True)
nb = nbf.v4.new_notebook()

def md(text):
    return nbf.v4.new_markdown_cell(text.strip())

def code(src):
    return nbf.v4.new_code_cell(src.strip())

cells = [
    md("# University Examination Result Analysis (Modular Program Design)\n**Datasets:** UCI Student Performance — Mathematics (student-mat.csv) & Portuguese (student-por.csv)"),

    code("""import sys
import os
import pandas as pd
import numpy as np

if os.path.exists('../modules'):
    sys.path.append('..')
elif os.path.exists('modules'):
    sys.path.append('.')

from modules.m1_data_loader import load_and_prepare_data, merge_student_data
from modules.m2_descriptive_stats import analyze_numerical, analyze_skewness, analyze_categorical
from modules.m3_visualizations import (
    plot_distributions, plot_boxplots_and_bars, plot_factor_bars,
    plot_trends, plot_heatmaps, plot_pca_and_interactive, plot_paired_students
)
from modules.m4_probability import compute_probability_tables, apply_bayes_theorem
from modules.m5_inferential_stats import compute_confidence_intervals, run_hypothesis_tests, run_one_way_anova
from modules.m6_linear_algebra_pca import perform_matrix_pca

print("All 6 custom user-defined modules imported successfully!")"""),

    md("# 1. Data Understanding & Variable Classification"),

    md("""### Dataset Structure & Merged Cohort Overview
* **Individual Datasets:** Multivariate, cross-sectional datasets (**33 variables** each; **395 observations** in Math and **649 observations** in Portuguese).
* **Merged Dataset (df_merged):** Merging both subjects on **13 static demographic and family attributes** identifies the **382 common students** enrolled in both courses (382 rows, with _math and _port suffixes), holding family background constant for a true within-student comparison.
* **Target Variables:** **G3** (Final Grade, 0–20) is the primary target variable, with intermediate grading periods **G1** and **G2**.

| Pandas Type | Statistical Scale | Count | Variables in Dataset |
| :--- | :--- | :---: | :--- |
| **object** | **Categorical — Binary** (2 categories) | 13 | school, sex, address, famsize, Pstatus, schoolsup, famsup, paid, activities, nursery, higher, internet, romantic |
| **object** | **Categorical — Nominal** (3+ categories) | 4 | Mjob, Fjob, reason, guardian |
| **int64** | **Categorical — Ordinal** (ordered scales) | 10 | Medu (0–4), Fedu (0–4), traveltime (1–4), studytime (1–4), famrel (1–5), freetime (1–5), goout (1–5), Dalc (1–5), Walc (1–5), health (1–5) |
| **int64** | **Numerical — Discrete** (countable integers) | 6 | age (15–22), failures (0–4), absences (0–93), G1 (0–20), G2 (0–20), G3 (0–20) |
| **float64** | **Numerical — Continuous** | 0 | None (all numeric fields are stored as whole integers) |"""),

    code("""drive_math = '/content/drive/MyDrive/Colab Notebooks/student-mat.csv'
drive_port = '/content/drive/MyDrive/Colab Notebooks/student-por.csv'

math_path = drive_math if os.path.exists(drive_math) else 'data/student-mat.csv'
port_path = drive_port if os.path.exists(drive_port) else 'data/student-por.csv'

df_math, df_port = load_and_prepare_data(math_path, port_path)
df_merged = merge_student_data(df_math, df_port)

print(f"Math Shape: {df_math.shape} | Portuguese Shape: {df_port.shape} | Merged Shape: {df_merged.shape}")
display(df_math.head(3))
display(df_port.head(3))"""),

    md("# 2. Descriptive Statistical Analysis"),

    md("""### Methodological Foundation: Separation by Measurement Scale
* **6 True Numerical Columns (age, failures, absences, G1, G2, G3):** Valid for Mean, Variance, Standard Deviation, Five-Number Summary, and IQR Outlier Detection.
* **10 Ordinal Columns (Medu, Fedu, traveltime, studytime, famrel, freetime, goout, Dalc, Walc, health):** Ordered survey scales evaluated using Mode, Median, and IQR.
* **Nominal & Binary Columns:** Evaluated using Mode and **Mode (%)** to detect category dominance and class imbalance."""),

    code("""math_num_stats = analyze_numerical(df_math)
port_num_stats = analyze_numerical(df_port)

print("=== MATH: NUMERICAL SUMMARY ===")
display(math_num_stats)
print("=== PORTUGUESE: NUMERICAL SUMMARY ===")
display(port_num_stats)

comparison_df = pd.DataFrame({
    'Math Mean': math_num_stats['Mean'], 'Port Mean': port_num_stats['Mean'],
    'Mean Diff (M - P)': (math_num_stats['Mean'] - port_num_stats['Mean']).round(2),
    'Math Median': math_num_stats['Median'], 'Port Median': port_num_stats['Median'],
    'Math IQR': math_num_stats['IQR'], 'Port IQR': port_num_stats['IQR'],
    'Math Outliers': math_num_stats['Outlier Count'], 'Port Outliers': port_num_stats['Outlier Count']
})
print("=== COMPARATIVE SUMMARY: MATH VS. PORTUGUESE ===")
display(comparison_df)

print("=== SKEWNESS ANALYSIS (KARL PEARSON & FISHER-PEARSON) ===")
display(analyze_skewness(df_math))
display(analyze_skewness(df_port))

math_ord, math_nom = analyze_categorical(df_math)
port_ord, port_nom = analyze_categorical(df_port)
display(math_ord, math_nom)
display(port_ord, port_nom)"""),

    md("""### Descriptive Statistical Analysis: Key Findings
* **Central Tendency & Skewness:** **Absences** (Math Mean 5.71 vs. Median 4.0; Port Mean 3.66 vs. Median 2.0) and **past failures** are strongly **right-skewed**, pulled upward by a minority of extreme values. **G1 and G2** stay roughly symmetric, while **G3** leans **left-skewed** due to zero-score dropouts.
* **Spread & Outliers:** Math final grade variance (**20.99**) is double Portuguese (**10.44**). For **failures**, Q1 = 0 and Q3 = 0 gives an **IQR of 0.0**, flagging every student with 1+ past failures (21.0% in Math, 15.4% in Portuguese) as an outlier.
* **Categorical Mode (%):** Features like **higher = yes (94.9% Math, 89.4% Port)** and **Pstatus = T (89.6% Math, 87.7% Port)** are heavily concentrated in one category, while **sex**, **famsup**, and **activities** are balanced around 50%–61%."""),

    md("# 3. Data Visualizations"),

    code("""plot_distributions(df_math, df_port)"""),

    md("""#### Key Takeaways: Distribution Plots & KDE Curve
* **Math vs. Portuguese Grades:** Portuguese grades cluster tightly around **11 to 13** (Mean 11.91, Median 12.0), whereas Math shows a spike of **38 students (9.6%) scoring 0**, pulling the Math average down to **10.42**.
* **KDE Curve & Skewness:** The smooth KDE curve confirms a strong **right-skewed tail** in absences (up to 75 in Math, 32 in Portuguese) and a **left-skewed bump at 0** in Math final grades."""),

    code("""plot_boxplots_and_bars(df_math, df_port)
plot_factor_bars(df_math, "Math")
plot_factor_bars(df_port, "Portuguese")"""),

    md("""#### Key Takeaways: Comparison Boxplots & Factor Bar Graphs
* **School & Gender Gaps:** **Gabriel Pereira (GP)** outperforms **Mousinho da Silveira (MS)** in both subjects. Male students score slightly higher in Math (10.9 vs. 10.0), whereas female students lead in Portuguese (12.3 vs. 11.4).
* **Study Time, Travel & Home Internet:** Studying **5 to 10 hours/week**, shorter commutes, home internet access, and higher parental education (**Medu, Fedu**) consistently correspond to higher average grades."""),

    code("""plot_trends(df_math, "Math")
plot_trends(df_port, "Portuguese")"""),

    md("""#### Key Takeaways: Relationships & Term Progression
* **Term Progression:** Portuguese averages climb steadily from **G1 to G3** across all study-time groups, whereas Math averages stay flat or dip slightly on the final exam.
* **Study Time Payoff:** Studying 5+ hours/week cuts Poor (0–10) grades in Portuguese from **43% down to 15%** and in Math from **50% down to 37%**."""),

    code("""plot_heatmaps(df_math, "Math")
plot_heatmaps(df_port, "Portuguese")
plot_pca_and_interactive(df_math, "Math", bar_color="steelblue")
plot_pca_and_interactive(df_port, "Portuguese", bar_color="firebrick")
plot_paired_students(df_merged)"""),

    md("""#### Key Takeaways: Heatmaps, PCA & Paired 382 Common Students
* **Correlation vs. Covariance:** **G1, G2, and G3** correlate strongest (**0.80 to 0.92**), while **past failures** are the strongest negative flag (**-0.36 to -0.39**). Raw **absences** dominate both unstandardized covariance heatmaps (64.0 in Math, 21.5 in Portuguese), proving why standardization is required before PCA.
* **Paired Within-Student Comparison (df_merged):** Among the **382 common students** enrolled in both subjects, **65.2%** score higher in Portuguese—averaging **+2.13 points higher** than Math (cross-subject correlation **r = 0.48**), and students who scored 0 in Math still passed Portuguese comfortably (6 to 15)."""),

    md("# 4. Probability & Bayes' Theorem Analysis"),

    code("""math_basic, math_cond = compute_probability_tables(df_math, "Math")
port_basic, port_cond = compute_probability_tables(df_port, "Portuguese")

print("=== 1. BASIC (MARGINAL) PROBABILITIES ===")
display(pd.concat([math_basic, port_basic], axis=1))

print("=== 2. CONDITIONAL PROBABILITIES ===")
display(pd.concat([math_cond, port_cond], axis=1))

bayes_df = pd.DataFrame([
    apply_bayes_theorem(df_math, "Math"),
    apply_bayes_theorem(df_port, "Portuguese")
]).set_index("Subject")
print("=== 3. BAYES' THEOREM: P(PAST FAILURES | FAILED COURSE) ===")
display(bayes_df)"""),

    md("""### Real-World Interpretation: Probability & Bayes' Theorem
* **Basic & Conditional Odds:** Baseline pass rates are **84.6% in Portuguese** vs. **67.1% in Math**. Having **1+ past failures** cuts passing chances roughly in half (**75.0% → 37.3%** in Math; **90.7% → 51.0%** in Portuguese), while studying **5+ hours/week** nearly doubles the odds of an excellent grade (G3 ≥ 15).
• Bayes' Theorem Diagnostic Insight: Given that a student failed the final exam, the posterior probability that they had prior class failures is 49.0% in Portuguese (nearly half are repeat strugglers) vs. 40.0% in Math (meaning 60.0% of failing Math students entered with zero prior failures)."""),md("# 5. Inferential Statistical Analysis (CI, Hypothesis Testing & ANOVA)"),code("""ci_df = pd.concat([
compute_confidence_intervals(df_math, "Math"),
compute_confidence_intervals(df_port, "Portuguese")
], ignore_index=True).set_index(["Subject", "Parameter"])
print("=== 1. 95% CONFIDENCE INTERVALS ===")
display(ci_df)
print("=== 2. HYPOTHESIS TESTING SUMMARY (α = 0.05) ===")
display(run_hypothesis_tests(df_math, df_port, df_merged))
print("=== 3. ONE-WAY ANOVA & PRACTICAL EFFECT SIZE (η²) ===")
display(run_one_way_anova(df_math, df_port))"""),
md("""### Key Findings: Statistical Significance vs. Practical Relevance
• Non-Overlapping 95% Confidence Intervals: Mean G3 in Math [9.96, 10.87] and Portuguese [11.66, 12.16] do not overlap, confirming a statistically real subject performance gap.
• Hypothesis Tests (α = 0.05): Paired T-Test on the 382 common students (t = 9.977, p = 5.56e-21), Two-Proportion Z-Test on pass rates (z = 6.618, p = 3.65e-11), and Chi-Square tests on past failures (p < 1e-9) are all highly significant.
• One-Way ANOVA & Practical Relevance: Weekly study time is statistically significant with a Medium effect size in Portuguese (F = 15.876, p < 0.0001, η² = 6.9%) but not statistically significant in Math (F = 1.728, p = 0.1607, η² = 1.3%). Parental education (Medu) is significant in both subjects with Small-to-Medium practical effect sizes (5.9%–6.3%)."""),md("# 6. Linear Algebra & Matrix PCA Decomposition"),code("""math_eigen, math_loadings, k_math = perform_matrix_pca(df_math)
print(f"=== MATH: EIGEN-DECOMPOSITION (Selected {k_math} components for ≥80% variance) ===")
display(math_eigen, math_loadings)
port_eigen, port_loadings, k_port = perform_matrix_pca(df_port)
print(f"=== PORTUGUESE: EIGEN-DECOMPOSITION (Selected {k_port} components for ≥80% variance) ===")
display(port_eigen, port_loadings)"""),
md("""### Key Findings: Eigenvalue Decomposition & Component Loadings
• Component Selection: 4 components in Math (70.23%) and 3 in Portuguese (61.48%) satisfy the Kaiser criterion (λ > 1), while retaining 6 principal components preserves 87.08% (Math) and 87.91% (Portuguese) of total variance—compressing dimensionality by 40%.
• Physical Meaning of Top Eigenvectors: PC1 (32.47% | 34.50%) is an Academic Performance axis (G1–G3 vs. failures); PC2 (15.41% | 15.18%) is a Socioeconomic Background axis (Medu and Fedu vs. travel time); and PC3 (12.00% | 11.80%) is an Age & Attendance Discipline axis."""),md("""# 7. Data-Driven Insights & Final Key Findings

1. Core Patterns

• Portuguese Outperforms Math Across Every Metric: Portuguese has a higher pass rate (84.6% vs. 67.1%), tighter grade consistency (Variance 10.44 vs. 20.99), and a +2.13 point paired advantage for the exact same 382 students (df_merged).
• Gender Reversal: Male students score significantly higher in Math (10.9 vs. 10.0, p = 0.0396), whereas female students score significantly higher in Portuguese (12.3 vs. 11.4, p = 0.0011).

2. Key Relationships & Latent Dimensions

• Academic Momentum: Earlier grades (G1, G2) strongly lock in final scores (r = 0.80–0.92), while weekly study time (5+ hours) boosts grades most strongly in Portuguese (cutting Poor grades from 43% to 15%).
• Three Latent Student Dimensions: PCA decomposition isolates Academic Performance (PC1), Socioeconomic Background (PC2), and Attendance & Maturity (PC3) as the primary structural axes.

3. Anomalies, Risks & Opportunities

• Zero-Score Math Dropouts (Anomalies): 38 students (9.6%) scored 0 in Math despite many having passing G1 grades (4–12) and passing Portuguese (6–15), indicating sudden exam absences or subject-specific dropouts.
• Past Failures (#1 Risk Factor): Prior class failures cut passing odds roughly in half (75.0% → 37.3% in Math; 90.7% → 51.0% in Portuguese). Bayes' Theorem shows 49.0% of failing Portuguese students are repeat strugglers (who need early remedial tutoring), whereas 60.0% of failing Math students had zero prior failures (requiring mid-year engagement checks).

4. Limitations

• G1/G2 Dominance: Predicting G3 with G1 and G2 is straightforward, whereas predicting at the start of the year without them is harder since demographic factors have small-to-medium individual effect sizes (η² = 1.3%–6.9%).
• Sample Imbalance & Self-Report Bias: Gabriel Pereira (GP) represents 88.4% of the Math sample, and lifestyle ratings are self-reported by teenagers.""")
]
nb['cells'] = cells
output_path = 'notebooks/Student_Performance_Modular.ipynb'
with open(output_path, 'w', encoding='utf-8') as f:
    nbf.write(nb, f)
print("Successfully generated complete modular notebook at:", output_path)
