import pandas as pd

NUM_COLS = ['age', 'failures', 'absences', 'G1', 'G2', 'G3']
ORDINAL_COLS = ['Medu', 'Fedu', 'traveltime', 'studytime', 
                'famrel', 'freetime', 'goout', 'Dalc', 'Walc', 'health']

def analyze_numerical(df):
    """Computes Mean, Median, Variance, SD, 5-Number Summary, and IQR Outliers."""
    results = []
    for col in NUM_COLS:
        s = df[col]
        mean_val, median_val, std_val = s.mean(), s.median(), s.std()
        q1, q3 = s.quantile(0.25), s.quantile(0.75)
        iqr = q3 - q1
        lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        outliers = s[(s < lower) | (s > upper)]
        skew_val = s.skew()
        shape = "Right-Skewed" if skew_val > 0.5 else ("Left-Skewed" if skew_val < -0.5 else "Approx. Symmetric")
        results.append({
            'Variable': col, 'Mean': round(mean_val, 2), 'Median': round(median_val, 2),
            'Variance': round(s.var(), 2), 'Std Dev': round(std_val, 2),
            'Min': s.min(), 'Q1 (25%)': q1, 'Q3 (75%)': q3, 'Max': s.max(),
            'IQR': round(iqr, 2), 'Lower Fence': round(lower, 2), 'Upper Fence': round(upper, 2),
            'Outlier Count': len(outliers), 'Outliers (%)': round((len(outliers)/len(s))*100, 1),
            'Distribution': shape
        })
    return pd.DataFrame(results).set_index('Variable')

def analyze_skewness(df):
    """Computes Karl Pearson and Fisher-Pearson skewness coefficients."""
    rows = []
    for col in NUM_COLS:
        s = df[col]
        kp_skew = (3 * (s.mean() - s.median())) / s.std()
        fp_skew = s.skew()
        shape = "Right-Skewed" if fp_skew > 0.5 else ("Left-Skewed" if fp_skew < -0.5 else "Approx. Symmetric")
        rows.append({
            'Variable': col, 'Mean': round(s.mean(), 2), 'Median': round(s.median(), 2),
            'Std Dev': round(s.std(), 2), 'Karl Pearson Skew': round(kp_skew, 2),
            'Fisher-Pearson Skew': round(fp_skew, 2), 'Distribution Shape': shape
        })
    return pd.DataFrame(rows).set_index('Variable')

def analyze_categorical(df):
    """Returns Ordinal (Mode, Median, IQR) and Nominal/Binary (Mode %) tables."""
    ord_df = pd.DataFrame({
        'Mode': df[ORDINAL_COLS].mode().iloc[0], 'Min': df[ORDINAL_COLS].min(),
        'Q1': df[ORDINAL_COLS].quantile(0.25), 'Median': df[ORDINAL_COLS].median(),
        'Q3': df[ORDINAL_COLS].quantile(0.75), 'Max': df[ORDINAL_COLS].max(),
        'IQR': df[ORDINAL_COLS].quantile(0.75) - df[ORDINAL_COLS].quantile(0.25)
    })
    nominal_cols = df.select_dtypes(include=['object']).columns.tolist()
    nom_df = df[nominal_cols].describe().T[['count', 'unique', 'top', 'freq']]
    nom_df.columns = ['Total Count', 'Unique Categories', 'Mode (Top)', 'Mode Frequency']
    nom_df['Mode (%)'] = ((nom_df['Mode Frequency'] / nom_df['Total Count']) * 100).round(1)
    return ord_df, nom_df
