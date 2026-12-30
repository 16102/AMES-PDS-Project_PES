import pandas as pd

def compute_probability_tables(df, subject_name):
    passed = df['G3'] >= 10
    excellent = df['G3'] >= 15
    no_failures = df['failures'] == 0
    has_failures = df['failures'] > 0
    high_study = df['studytime'] >= 3
    has_internet = df['internet'] == 'yes'
    
    basic_vals = [passed.mean(), excellent.mean(), has_failures.mean(), high_study.mean()]
    basic_df = pd.DataFrame({
        'Basic Probability Event': ['P(Pass: G3 ≥ 10)', 'P(Excellent: G3 ≥ 15)', 'P(Past Failures > 0)', 'P(High Study Time ≥ 5h)'],
        f'{subject_name} Prob': [round(v, 4) for v in basic_vals],
        f'{subject_name} (%)': [f"{v*100:.1f}%" for v in basic_vals]
    }).set_index('Basic Probability Event')
    
    cond_vals = [
        passed[no_failures].mean(), passed[has_failures].mean(),
        excellent[high_study].mean(), excellent[~high_study].mean(),
        passed[has_internet].mean(), passed[~has_internet].mean()
    ]
    cond_df = pd.DataFrame({
        'Conditional Probability Event': [
            'P(Pass | No Past Failures)', 'P(Pass | Has Past Failures)',
            'P(Excellent | Study ≥ 5h)', 'P(Excellent | Study < 5h)',
            'P(Pass | Home Internet = Yes)', 'P(Pass | Home Internet = No)'
        ],
        f'{subject_name} Prob': [round(v, 4) for v in cond_vals],
        f'{subject_name} (%)': [f"{v*100:.1f}%" for v in cond_vals]
    }).set_index('Conditional Probability Event')
    
    return basic_df, cond_df

def apply_bayes_theorem(df, subject_name):
    failed_course = df['G3'] < 10
    past_failures = df['failures'] > 0
    p_B = past_failures.mean()
    p_A = failed_course.mean()
    p_A_given_B = failed_course[past_failures].mean()
    p_B_given_A_bayes = (p_A_given_B * p_B) / p_A
    p_B_given_A_direct = past_failures[failed_course].mean()
    
    return {
        'Subject': subject_name,
        'Prior P(Past Failures)': f"{p_B*100:.1f}%",
        'Marginal P(Fail Course)': f"{p_A*100:.1f}%",
        'Likelihood P(Fail Course | Past Failures)': f"{p_A_given_B*100:.1f}%",
        'Posterior via Bayes P(Past Failures | Fail Course)': f"{p_B_given_A_bayes*100:.1f}%",
        'Direct Verification': f"{p_B_given_A_direct*100:.1f}%"
    }
