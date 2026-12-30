import pandas as pd

def classify_performance(grade):
    if grade <= 10:
        return 'Poor (0-10)'
    elif grade <= 14:
        return 'Fair (11-14)'
    return 'Excellent (15-20)'

def load_and_prepare_data(math_path, port_path):
    """Loads Math and Portuguese CSVs and adds performance remark categories."""
    df_math = pd.read_csv(math_path)
    df_port = pd.read_csv(port_path)
    df_math['remarks'] = df_math['G3'].apply(classify_performance)
    df_port['remarks'] = df_port['G3'].apply(classify_performance)
    return df_math, df_port

def merge_student_data(df_math, df_port):
    """Merges both datasets on 13 static demographic attributes (382 common students)."""
    merge_cols = [
        "school", "sex", "age", "address", "famsize", "Pstatus",
        "Medu", "Fedu", "Mjob", "Fjob", "reason", "nursery", "internet"
    ]
    df_merged = pd.merge(df_math, df_port, on=merge_cols, suffixes=('_math', '_port'))
    df_merged['grade_diff'] = df_merged['G3_port'] - df_merged['G3_math']
    return df_merged
