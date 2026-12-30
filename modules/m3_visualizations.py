import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import plotly.express as px
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

MULTI_COLS = ['age', 'Medu', 'Fedu', 'traveltime', 'studytime',
              'failures', 'absences', 'G1', 'G2', 'G3']

def _save_fig(filename):
    fig_dir = '/content/drive/MyDrive/Colab Notebooks/AMES-PDS_Project/figures'
    if not os.path.exists('/content/drive/MyDrive/Colab Notebooks/AMES-PDS_Project'):
        fig_dir = '../figures' if os.path.exists('../modules') else 'figures'
    os.makedirs(fig_dir, exist_ok=True)
    plt.savefig(os.path.join(fig_dir, filename), dpi=300, bbox_inches='tight')

def plot_distributions(df_math, df_port):
    fig, axes = plt.subplots(2, 2, figsize=(15, 9))
    fig.suptitle('Distribution Plots: Final Grades & Absences (Math vs. Portuguese)', fontsize=15, fontweight='bold')
    ax0, ax1, ax2, ax3 = axes.flatten()

    sns.histplot(df_math['G3'], bins=20, kde=True, color='steelblue', ax=ax0)
    ax0.axvline(df_math['G3'].mean(), color='red', linestyle='--', label=f"Mean: {df_math['G3'].mean():.2f}")
    ax0.axvline(df_math['G3'].median(), color='green', linestyle='-', label=f"Median: {df_math['G3'].median():.1f}")
    ax0.set_title('Math: Final Grade (G3) Distribution', fontweight='bold')
    ax0.legend()

    sns.histplot(df_port['G3'], bins=20, kde=True, color='firebrick', ax=ax1)
    ax1.axvline(df_port['G3'].mean(), color='blue', linestyle='--', label=f"Mean: {df_port['G3'].mean():.2f}")
    ax1.axvline(df_port['G3'].median(), color='green', linestyle='-', label=f"Median: {df_port['G3'].median():.1f}")
    ax1.set_title('Portuguese: Final Grade (G3) Distribution', fontweight='bold')
    ax1.legend()

    sns.histplot(df_math['absences'], bins=20, kde=True, color='teal', ax=ax2)
    ax2.set_title('Math: Absences Distribution (Right-Skewed)', fontweight='bold')

    sns.histplot(df_port['absences'], bins=20, kde=True, color='coral', ax=ax3)
    ax3.set_title('Portuguese: Absences Distribution (Right-Skewed)', fontweight='bold')

    plt.tight_layout()
    _save_fig('01_distributions_histograms_kde.png')
    plt.show()

def plot_boxplots(df_math, df_port):
    fig, axes = plt.subplots(1, 3, figsize=(17, 5))
    fig.suptitle('Comparison Plots: Boxplots (Five-Number Summary & Outliers)', fontsize=15, fontweight='bold')
    ax0, ax1, ax2 = axes

    sns.boxplot(data=df_math, x='school', y='G3', hue='school', palette='Set1', legend=False, ax=ax0)
    ax0.set_title('Math: Final Grade by School', fontweight='bold')

    sns.boxplot(data=df_port, x='school', y='G3', hue='school', palette='Set1', legend=False, ax=ax1)
    ax1.set_title('Portuguese: Final Grade by School', fontweight='bold')

    sns.boxplot(data=df_math, x='studytime', y='G3', hue='studytime', palette='Set2', legend=False, ax=ax2)
    ax2.set_title('Math: Final Grade by Weekly Study Time (1-4)', fontweight='bold')

    plt.tight_layout()
    _save_fig('02_comparison_boxplots.png')
    plt.show()

def plot_categorical_bars(df_math, df_port):
    fig, axes = plt.subplots(1, 3, figsize=(17, 5))
    fig.suptitle('Comparison Plots: Categorical Bar Graphs', fontsize=15, fontweight='bold')
    ax0, ax1, ax2 = axes

    sns.countplot(data=df_math, x='Mjob', order=df_math['Mjob'].value_counts().index, hue='Mjob', palette='viridis', legend=False, ax=ax0)
    ax0.set_title("Math: Mother's Occupation Count", fontweight='bold')

    sns.barplot(data=df_math, x='Medu', y='G3', hue='Medu', palette='Blues_d', errorbar=None, legend=False, ax=ax1)
    ax1.set_title("Math: Mother's Education (0-4) vs. Mean Grade", fontweight='bold')

    sns.barplot(data=df_port, x='Fedu', y='G3', hue='Fedu', palette='Greens_d', errorbar=None, legend=False, ax=ax2)
    ax2.set_title("Portuguese: Father's Education (0-4) vs. Mean Grade", fontweight='bold')

    plt.tight_layout()
    _save_fig('03_categorical_bar_graphs.png')
    plt.show()

def plot_factor_bars(df, subject_name):
    fig, axes = plt.subplots(2, 3, figsize=(17, 10))
    fig.suptitle(f'{subject_name} Dataset: Average Final Grade (G3) Across Key Factors', fontsize=15, fontweight='bold')
    flat_axes = axes.flatten()
    factors = [
        ('school', 'School (GP vs. MS)', 'Set1'),
        ('sex', 'Biological Sex (F vs. M)', 'Set2'),
        ('Pstatus', 'Parent Cohabitation (T: Together, A: Apart)', 'Pastel1'),
        ('internet', 'Home Internet Access (Yes vs. No)', 'Set3'),
        ('traveltime', 'Travel Time (1: <15m to 4: >1h)', 'Blues'),
        ('studytime', 'Weekly Study Time (1: <2h to 4: >10h)', 'Greens')
    ]
    for idx, (col, title, pal) in enumerate(factors):
        ax = flat_axes[idx]
        sns.barplot(data=df, x=col, y='G3', hue=col, palette=pal, errorbar=None, legend=False, ax=ax)
        ax.set_title(title, fontweight='bold')
        ax.set_xlabel('')
        ax.set_ylim(0, 15)

    plt.tight_layout()
    plt.subplots_adjust(top=0.90)
    _save_fig(f'04_factor_bars_{subject_name.lower()}.png')
    plt.show()

def plot_trends(df, subject_name):
    fig, axes = plt.subplots(2, 2, figsize=(16, 11))
    fig.suptitle(f'Relationship & Trend Plots ({subject_name} Dataset)', fontsize=15, fontweight='bold')
    ax0, ax1, ax2, ax3 = axes.flatten()

    sns.scatterplot(data=df, x='absences', y='G3', hue='sex', palette='Set1', alpha=0.7, ax=ax0)
    ax0.set_title('Scatter Plot: Absences vs. Final Grade (G3)', fontweight='bold')

    df.groupby('studytime')[['G1', 'G2', 'G3']].mean().T.plot(marker='o', linewidth=2.5, ax=ax1)
    ax1.set_title('Line Plot: Average Grade Progression (G1 → G3) by Study Time', fontweight='bold')

    remark_order = ['Poor (0-10)', 'Fair (11-14)', 'Excellent (15-20)']
    sns.countplot(data=df, x='school', hue='remarks', hue_order=remark_order, palette='muted', ax=ax2)
    ax2.set_title(f'Grouped Bar Chart: Performance Level by School ({subject_name})', fontweight='bold')

    ct_pct = pd.crosstab(df['studytime'], df['remarks'], normalize='index').reindex(columns=remark_order, fill_value=0) * 100
    ct_pct.plot(kind='bar', stacked=True, color=['#e74c3c', '#f1c40f', '#2ecc71'], ax=ax3)
    ax3.set_title('Stacked Bar Chart: Performance Share (%) by Study Time', fontweight='bold')
    ax3.tick_params(axis='x', rotation=0)

    plt.tight_layout()
    _save_fig(f'05_trends_and_bars_{subject_name.lower()}.png')
    plt.show()

def plot_heatmaps(df, subject_name):
    fig, axes = plt.subplots(1, 2, figsize=(18, 7))
    fig.suptitle(f'Multivariate Analysis: Correlation vs. Covariance Heatmaps ({subject_name})', fontsize=15, fontweight='bold')
    ax0, ax1 = axes

    sns.heatmap(df[MULTI_COLS].corr(), annot=True, fmt='.2f', cmap='coolwarm', center=0, vmin=-1, vmax=1, ax=ax0)
    ax0.set_title('Correlation Heatmap (Standardized Scale)', fontweight='bold')

    sns.heatmap(df[MULTI_COLS].cov(), annot=True, fmt='.1f', cmap='YlGnBu', ax=ax1)
    ax1.set_title('Covariance Heatmap (Raw Unstandardized Scale)', fontweight='bold')

    plt.tight_layout()
    _save_fig(f'06_heatmaps_{subject_name.lower()}.png')
    plt.show()

def plot_pca_and_interactive(df, subject_name, bar_color='steelblue'):
    X_scaled = StandardScaler().fit_transform(df[MULTI_COLS])
    pca = PCA()
    X_pca = pca.fit_transform(X_scaled)
    exp_var = pca.explained_variance_ratio_ * 100
    cum_var = np.cumsum(exp_var)

    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle(f'PCA: Scree Plot & 2D Projection ({subject_name})', fontsize=15, fontweight='bold')
    ax0, ax1 = axes
    comps = range(1, len(MULTI_COLS) + 1)

    ax0.bar(comps, exp_var, alpha=0.75, color=bar_color, label='Individual Variance (%)')
    ax0.plot(comps, cum_var, marker='o', color='red', linewidth=2, label='Cumulative Variance (%)')
    ax0.axhline(80, color='gray', linestyle='--', label='80% Cutoff')
    ax0.set_title('Scree Plot: Variance Explained', fontweight='bold')
    ax0.set_xticks(comps)
    ax0.legend()

    sc = ax1.scatter(X_pca[:, 0], X_pca[:, 1], c=df['G3'], cmap='viridis', alpha=0.75, edgecolor='white', s=60)
    plt.colorbar(sc, ax=ax1, label='Final Grade (G3)')
    ax1.set_title(f'2D PCA Projection (PC1: {exp_var[0]:.1f}% + PC2: {exp_var[1]:.1f}%)', fontweight='bold')

    plt.tight_layout()
    _save_fig(f'07_pca_scree_projection_{subject_name.lower()}.png')
    plt.show()

    fig_px = px.scatter(
        df, x='G1', y='G3', color='remarks',
        category_orders={'remarks': ['Poor (0-10)', 'Fair (11-14)', 'Excellent (15-20)']},
        title=f'Interactive Plot: G1 vs. G3 — {subject_name}', width=800, height=450
    )
    fig_dir = '/content/drive/MyDrive/Colab Notebooks/AMES-PDS_Project/figures'
    os.makedirs(fig_dir, exist_ok=True)
    fig_px.write_html(os.path.join(fig_dir, f'08_interactive_g1_g3_{subject_name.lower()}.html'))
    fig_px.show()

def plot_paired_students(df_merged):
    r_val = df_merged['G3_math'].corr(df_merged['G3_port'])
    fig, axes = plt.subplots(1, 2, figsize=(15, 5))
    fig.suptitle('Paired Student Analysis: Same 382 Students Across Math & Portuguese', fontsize=14, fontweight='bold')
    ax0, ax1 = axes

    sns.regplot(data=df_merged, x='G3_math', y='G3_port', scatter_kws={'alpha': 0.5, 'color': 'purple'}, line_kws={'color': 'red'}, ax=ax0)
    ax0.plot([0, 20], [0, 20], linestyle='--', color='gray', label='Equal Score Line')
    ax0.set_title(f'Same Student Grades: Math vs. Portuguese (r = {r_val:.2f})', fontweight='bold')
    ax0.legend()

    mean_diff = df_merged['grade_diff'].mean()
    sns.histplot(df_merged['grade_diff'], bins=20, kde=True, color='teal', ax=ax1)
    ax1.axvline(0, color='black', linestyle='--', linewidth=1.5, label='Zero Difference')
    ax1.axvline(mean_diff, color='red', linestyle='-', linewidth=1.8, label=f'Mean Diff: +{mean_diff:.2f}')
    ax1.set_title('Paired Grade Difference (Portuguese − Math)', fontweight='bold')
    ax1.legend()

    plt.tight_layout()
    _save_fig('09_paired_students_comparison.png')
    plt.show()
