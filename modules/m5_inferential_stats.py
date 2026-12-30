import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.proportion import proportions_ztest

def compute_confidence_intervals(df, subject_name, confidence=0.95):
    n = len(df)
    alpha = 1 - confidence
    mean_g3 = df['G3'].mean()
    se_mean = stats.sem(df['G3'])
    ci_mean_low, ci_mean_high = stats.t.interval(confidence, df=n-1, loc=mean_g3, scale=se_mean)
    
    p_pass = (df['G3'] >= 10).mean()
    z_crit = stats.norm.ppf(1 - alpha / 2)
    se_prop = np.sqrt((p_pass * (1 - p_pass)) / n)
    ci_prop_low = p_pass - z_crit * se_prop
    ci_prop_high = p_pass + z_crit * se_prop
    
    return pd.DataFrame({
        'Subject': [subject_name, subject_name],
        'Parameter': ['Mean Final Grade (G3)', 'Passing Proportion (G3 ≥ 10)'],
        'Sample Estimate': [f"{mean_g3:.2f}", f"{p_pass*100:.1f}%"],
        'Standard Error': [f"{se_mean:.3f}", f"{se_prop*100:.2f}%"],
        '95% CI Lower': [f"{ci_mean_low:.2f}", f"{ci_prop_low*100:.1f}%"],
        '95% CI Upper': [f"{ci_mean_high:.2f}", f"{ci_prop_high*100:.1f}%"],
        'Margin of Error (±)': [f"± {(ci_mean_high - mean_g3):.2f}", f"± {(z_crit * se_prop)*100:.1f}%"]
    })

def run_hypothesis_tests(df_math, df_port, df_merged, alpha=0.05):
    rows = []
    for name, df in [('Math', df_math), ('Portuguese', df_port)]:
        t_stat, p_val = stats.ttest_ind(df[df['sex'] == 'M']['G3'], df[df['sex'] == 'F']['G3'], equal_var=False)
        rows.append({
            'Test Type': 'Independent T-Test (Welch)', 'Dataset': name,
            'Hypothesis Tested': 'Mean G3: Male vs. Female',
            'Test Statistic': f"t = {t_stat:.3f}", 'p-value': f"{p_val:.4f}",
            'Significant (α=0.05)?': 'Yes (Reject H0)' if p_val < alpha else 'No (Fail to Reject H0)'
        })
    t_paired, p_paired = stats.ttest_rel(df_merged['G3_port'], df_merged['G3_math'])
    rows.append({
        'Test Type': 'Paired T-Test', 'Dataset': 'Merged (n=382)',
        'Hypothesis Tested': 'Same Student: Port G3 vs. Math G3',
        'Test Statistic': f"t = {t_paired:.3f}", 'p-value': f"{p_paired:.2e}",
        'Significant (α=0.05)?': 'Yes (Reject H0)' if p_paired < alpha else 'No (Fail to Reject H0)'
    })
    counts = np.array([(df_port['G3'] >= 10).sum(), (df_math['G3'] >= 10).sum()])
    nobs = np.array([len(df_port), len(df_math)])
    z_stat, p_z = proportions_ztest(counts, nobs)
    rows.append({
        'Test Type': 'Two-Proportion Z-Test', 'Dataset': 'Port vs. Math',
        'Hypothesis Tested': 'Pass Rate (G3 ≥ 10): Port vs. Math',
        'Test Statistic': f"z = {z_stat:.3f}", 'p-value': f"{p_z:.2e}",
        'Significant (α=0.05)?': 'Yes (Reject H0)' if p_z < alpha else 'No (Fail to Reject H0)'
    })
    for name, df in [('Math', df_math), ('Portuguese', df_port)]:
        ct = pd.crosstab(df['failures'] > 0, df['G3'] >= 10)
        chi2, p_chi, dof, _ = stats.chi2_contingency(ct)
        rows.append({
            'Test Type': 'Chi-Square Independence', 'Dataset': name,
            'Hypothesis Tested': 'Past Failures vs. Course Pass/Fail',
            'Test Statistic': f"χ² = {chi2:.3f} (df={dof})", 'p-value': f"{p_chi:.2e}",
            'Significant (α=0.05)?': 'Yes (Reject H0)' if p_chi < alpha else 'No (Fail to Reject H0)'
        })
    return pd.DataFrame(rows)

def run_one_way_anova(df_math, df_port, alpha=0.05):
    anova_rows = []
    factors = [
        ('studytime', 'Weekly Study Time (4 Groups)'),
        ('Medu', "Mother's Education (5 Groups)"),
        ('Mjob', "Mother's Occupation (5 Groups)")
    ]
    for name, df in [('Math', df_math), ('Portuguese', df_port)]:
        for col, desc in factors:
            groups = [group['G3'].values for _, group in df.groupby(col)]
            f_stat, p_val = stats.f_oneway(*groups)
            grand_mean = df['G3'].mean()
            ss_total = ((df['G3'] - grand_mean) ** 2).sum()
            ss_between = sum(len(g) * ((g.mean() - grand_mean) ** 2) for g in groups)
            eta_sq = ss_between / ss_total
            effect_label = (
                "Negligible (<1%)" if eta_sq < 0.01 else
                "Small (1%–5.9%)" if eta_sq < 0.06 else
                "Medium (6%–13.9%)" if eta_sq < 0.14 else "Large (≥14%)"
            )
            anova_rows.append({
                'Dataset': name, 'Grouping Factor': desc, 'F-Statistic': f"{f_stat:.3f}",
                'p-value': f"{p_val:.4f}", 'Significant (α=0.05)?': 'Yes (Reject H0)' if p_val < alpha else 'No (Fail to Reject H0)',
                'Eta-Squared (η²)': f"{eta_sq:.3f} ({eta_sq*100:.1f}%)", 'Practical Relevance': effect_label
            })
    return pd.DataFrame(anova_rows)
