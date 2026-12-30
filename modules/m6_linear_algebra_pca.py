import numpy as np
import pandas as pd

MULTI_COLS = ['age', 'Medu', 'Fedu', 'traveltime', 'studytime', 
              'failures', 'absences', 'G1', 'G2', 'G3']

def perform_matrix_pca(df):
    """Performs Matrix Setup, Mean-Centering, Eigen-Decomposition & PCA Component Selection."""
    X = df[MULTI_COLS].to_numpy(dtype=float)
    n, p = X.shape
    X_centered = X - np.mean(X, axis=0)
    Z = X_centered / np.std(X, axis=0, ddof=1)
    corr_matrix = (Z.T @ Z) / (n - 1)
    
    eigenvalues, eigenvectors = np.linalg.eigh(corr_matrix)
    sorted_idx = np.argsort(eigenvalues)[::-1]
    eigenvalues = eigenvalues[sorted_idx]
    eigenvectors = eigenvectors[:, sorted_idx]
    
    explained_var_ratio = (eigenvalues / np.sum(eigenvalues)) * 100
    cumulative_var = np.cumsum(explained_var_ratio)
    k_selected = int(np.argmax(cumulative_var >= 80.0) + 1)
    
    eigen_summary = pd.DataFrame({
        'Component': [f'PC{i+1}' for i in range(p)],
        'Eigenvalue (λ)': np.round(eigenvalues, 4),
        'Explained Variance (%)': np.round(explained_var_ratio, 2),
        'Cumulative Variance (%)': np.round(cumulative_var, 2),
        'Kaiser Criterion (λ > 1)': ['Keep' if val > 1.0 else 'Drop' for val in eigenvalues]
    }).set_index('Component')
    
    loadings_df = pd.DataFrame(
        eigenvectors[:, :3],
        index=MULTI_COLS,
        columns=['PC1 Loading', 'PC2 Loading', 'PC3 Loading']
    ).round(3)
    
    return eigen_summary, loadings_df, k_selected
