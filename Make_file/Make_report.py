
# ============================================================
# STEP 3: GENERATE FORMAL COLLEGE PROJECT REPORT PDF
# PES UNIVERSITY - M.Tech Data Science & AI
# ============================================================

!pip install -q fpdf2

import os
import sys
import importlib
from fpdf import FPDF

# ------------------------------------------------------------
# 1. PROJECT DIRECTORY AND MODULE IMPORTS
# ------------------------------------------------------------

project_root = '/content/drive/MyDrive/Colab Notebooks/AMES-PDS_Project'

os.chdir(project_root)

if project_root not in sys.path:
    sys.path.insert(0, project_root)

import modules.m3_visualizations as m3
importlib.reload(m3)

from modules.m1_data_loader import (
    load_and_prepare_data,
    merge_student_data
)

# ------------------------------------------------------------
# 2. LOAD DATA AND GENERATE ALL FIGURES
# ------------------------------------------------------------

df_math, df_port = load_and_prepare_data(
    'data/student-mat.csv',
    'data/student-por.csv'
)

df_merged = merge_student_data(df_math, df_port)

# Generate visualizations

m3.plot_distributions(df_math, df_port)
m3.plot_boxplots(df_math, df_port)
m3.plot_categorical_bars(df_math, df_port)

m3.plot_factor_bars(df_math, "Math")
m3.plot_factor_bars(df_port, "Portuguese")

m3.plot_trends(df_math, "Math")
m3.plot_trends(df_port, "Portuguese")

m3.plot_heatmaps(df_math, "Math")
m3.plot_heatmaps(df_port, "Portuguese")

m3.plot_pca_and_interactive(
    df_math, "Math", bar_color="steelblue"
)

m3.plot_pca_and_interactive(
    df_port, "Portuguese", bar_color="firebrick"
)

m3.plot_paired_students(df_merged)

# ------------------------------------------------------------
# 3. CREATE PDF CLASS
# ------------------------------------------------------------

class CollegeReportPDF(FPDF):

    def header(self):

        if self.page_no() > 1:

            self.set_font('Helvetica', 'I', 9)
            self.set_text_color(100, 100, 100)

            self.cell(
                0, 8,
                'AMES PDS Project Report | PES University - M.Tech in Data Science & AI (Sem 1)',
                align='R'
            )

            self.ln(10)

    def footer(self):

        if self.page_no() > 1:

            self.set_y(-15)

            self.set_font('Helvetica', 'I', 9)
            self.set_text_color(100, 100, 100)

            self.cell(
                0, 10,
                f'Page {self.page_no()}',
                align='C'
            )

    def section_title(self, title):

        self.set_font('Helvetica', 'B', 14)
        self.set_text_color(20, 55, 105)

        self.cell(0, 10, title, ln=True)

        self.set_draw_color(20, 55, 105)
        self.set_line_width(0.5)

        self.line(
            15,
            self.get_y(),
            195,
            self.get_y()
        )

        self.ln(4)

    def body_text(self, text):

        self.set_font('Helvetica', '', 10.5)
        self.set_text_color(30, 30, 30)

        self.multi_cell(0, 6, text)

        self.ln(3)

    def add_figure(self, img_path, caption, width=175):

        if not os.path.exists(img_path):

            print("Figure not found:", img_path)
            return

        # Calculate available page height
        available_height = (
            self.h - self.b_margin - self.get_y()
        )

        # Estimate image height using original aspect ratio
        from PIL import Image

        with Image.open(img_path) as img:

            img_width, img_height = img.size

        image_height = width * img_height / img_width

        required_height = image_height + 15

        if required_height > available_height:

            self.add_page()

        # Insert image
        self.image(
            img_path,
            x=17,
            w=width
        )

        self.ln(2)

        # Figure caption
        self.set_font('Helvetica', 'I', 9)
        self.set_text_color(80, 80, 80)

        self.multi_cell(
            0, 6,
            caption,
            align='C'
        )

        self.ln(5)


# ------------------------------------------------------------
# 4. INITIALIZE PDF
# ------------------------------------------------------------

pdf = CollegeReportPDF()

pdf.set_margins(15, 15, 15)

pdf.set_auto_page_break(
    auto=True,
    margin=18
)

# ------------------------------------------------------------
# 5. FORMAL COLLEGE COVER PAGE
# ------------------------------------------------------------

pdf.add_page()

# Double border

pdf.set_draw_color(20, 55, 105)
pdf.set_line_width(1.2)

pdf.rect(10, 10, 190, 277)

pdf.set_line_width(0.3)
pdf.rect(12, 12, 186, 273)

pdf.ln(22)

# University name

pdf.set_font('Helvetica', 'B', 22)
pdf.set_text_color(20, 55, 105)

pdf.cell(
    0, 12,
    'PES UNIVERSITY',
    align='C',
    ln=True
)

pdf.set_font('Helvetica', 'B', 13)
pdf.set_text_color(70, 70, 70)


pdf.cell(
    0, 8,
    'M.Tech in Data Science and Artificial Intelligence - Semester 1',
    align='C',
    ln=True
)

# Project title box

pdf.ln(22)

pdf.set_fill_color(240, 244, 250)
pdf.set_draw_color(20, 55, 105)

pdf.rect(
    22,
    pdf.get_y(),
    166,
    36,
    style='DF'
)

pdf.ln(6)

pdf.set_font('Helvetica', 'B', 20)
pdf.set_text_color(15, 40, 80)

pdf.cell(
    0, 11,
    'AMES PDS PROJECT REPORT',
    align='C',
    ln=True
)

pdf.set_font('Helvetica', 'I', 13)
pdf.set_text_color(50, 50, 50)

pdf.cell(
    0, 9,
    'University Examination Result Analysis (UCI Student Performance)',
    align='C',
    ln=True
)

# Subjects

pdf.ln(24)

pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(20, 55, 105)

pdf.cell(
    0, 8,
    'SUBJECTS COVERED',
    align='C',
    ln=True
)

pdf.set_font('Helvetica', '', 11.5)
pdf.set_text_color(30, 30, 30)

pdf.cell(
    0, 7,
    'Applied Mathematics & Engineering Statistics (AMES)',
    align='C',
    ln=True
)

pdf.cell(
    0, 7,
    'Python for Data Science (PDS)',
    align='C',
    ln=True
)

# Team members

pdf.ln(26)

pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(20, 55, 105)

pdf.cell(
    0, 8,
    'SUBMITTED BY - TEAM MEMBERS',
    align='C',
    ln=True
)

pdf.ln(3)

pdf.set_font('Helvetica', 'B', 13)
pdf.set_text_color(20, 20, 20)

pdf.cell(
    0, 8,
    '1. Anusha Bhambore',
    align='C',
    ln=True
)

pdf.cell(
    0, 8,
    '2. Bhuvan S',
    align='C',
    ln=True
)

# Academic year

pdf.ln(32)

pdf.set_font('Helvetica', 'I', 10.5)
pdf.set_text_color(90, 90, 90)

pdf.cell(
    0, 7,
    'Academic Year: 2026-2027 | M.Tech Data Science & AI (Sem 1)',
    align='C',
    ln=True
)

# ------------------------------------------------------------
# 6. PROJECT OVERVIEW
# ------------------------------------------------------------

pdf.add_page()

pdf.section_title(
    '1. Project Overview & Modular Architecture'
)

pdf.body_text(
    "This report presents an end-to-end statistical, probabilistic, "
    "visual, and linear-algebraic analysis of secondary education "
    "examination results using the UCI Student Performance dataset "
    "(Cortez & Silva, 2008). Two subject cohorts are evaluated: "
    "Mathematics (student-mat.csv, 395 students, 33 attributes) "
    "and Portuguese (student-por.csv, 649 students, 33 attributes). "
    "Merging both cohorts on 13 unchanging demographic and family "
    "variables isolates 382 common students enrolled in both subjects "
    "for controlled paired analysis.\n\n"

    "Following modular software engineering principles, all analytical "
    "routines are organized into six user-defined Python modules inside "
    "modules/: m1_data_loader.py, m2_descriptive_stats.py, "
    "m3_visualizations.py, m4_probability.py, "
    "m5_inferential_stats.py, and m6_linear_algebra_pca.py."
)

# ------------------------------------------------------------
# 7. DESCRIPTIVE STATISTICAL ANALYSIS
# ------------------------------------------------------------

pdf.section_title(
    '2. Descriptive Statistical Analysis'
)

pdf.body_text(
    "- Central Tendency & Spread: Portuguese final grades (G3) "
    "average 11.91 (Median 12.0, Variance 10.44, IQR 4.0), "
    "outperforming Mathematics (Mean 10.42, Median 11.0, "
    "Variance 20.99, IQR 6.0).\n"

    "- Skewness & Outliers: Absences are strongly right-skewed "
    "(Math Mean 5.71 vs. Median 4.0, max 75; Portuguese Mean 3.66 "
    "vs. Median 2.0, max 32). Math G3 is left-skewed (-0.73) "
    "due to 38 students (9.6%) scoring 0, compared to only "
    "15 students (2.3%) in Portuguese. Past failures have an "
    "IQR of 0.0 across both courses, flagging all students with "
    "1+ prior failures (21.0% in Math, 15.4% in Portuguese) "
    "as IQR outliers."
)

# ------------------------------------------------------------
# 8. VISUAL EXPLORATION
# ------------------------------------------------------------

pdf.section_title(
    '3. Visual Exploration & Paired Student Comparison'
)

pdf.add_figure(
    'figures/01_distributions_histograms_kde.png',
    'Figure 1: Final Grade (G3) & Absences Distributions with KDE Curves'
)

pdf.add_figure(
    'figures/02_comparison_boxplots.png',
    'Figure 2: Five-Number Summary & Outliers Across Schools and Study Time'
)

pdf.add_figure(
    'figures/05_trends_and_bars_math.png',
    'Figure 3: Mathematics Relationships, Term Progression (G1-G3) & Study Time Shares'
)

pdf.add_figure(
    'figures/05_trends_and_bars_portuguese.png',
    'Figure 4: Portuguese Relationships, Term Progression (G1-G3) & Study Time Shares'
)

pdf.add_figure(
    'figures/09_paired_students_comparison.png',
    'Figure 5: Paired Within-Student Analysis Across 382 Common Students (r = 0.48)'
)

# ------------------------------------------------------------
# 9. HEATMAPS AND PCA
# ------------------------------------------------------------

pdf.add_page()

pdf.section_title(
    '4. Multivariate Heatmaps & Principal Component Analysis (PCA)'
)

pdf.body_text(
    "- Correlation vs. Covariance: Early exam scores (G1, G2) "
    "correlate strongly with G3 (0.80 to 0.92), while past failures "
    "show the strongest negative correlation (-0.36 in Math, "
    "-0.39 in Portuguese). Raw covariance matrices are dominated "
    "by absences (variance 64.0 in Math, 21.5 in Portuguese), "
    "proving why standardization is mandatory before eigen-decomposition.\n"

    "- Eigen-Decomposition & Component Selection: Retaining 6 "
    "principal components preserves 87.08% of total variance in "
    "Math and 87.91% in Portuguese (exceeding the 80% cutoff). "
    "PC1 (32.47% Math | 34.50% Port) represents Academic Performance; "
    "PC2 (15.41% | 15.18%) represents Socioeconomic Background; "
    "and PC3 (12.00% | 11.80%) represents Age & Attendance Discipline."
)

pdf.add_figure(
    'figures/06_heatmaps_math.png',
    'Figure 6: Standardized Correlation vs. Unstandardized Covariance Heatmaps (Math)'
)

pdf.add_figure(
    'figures/07_pca_scree_projection_math.png',
    'Figure 7: Scree Plot & 2D PCA Projection Colored by Final Grade (Math)'
)

# ------------------------------------------------------------
# 10. PROBABILITY AND INFERENTIAL STATISTICS
# ------------------------------------------------------------

pdf.add_page()

pdf.section_title(
    '5. Probability, Bayes Theorem & Inferential Statistics'
)

pdf.body_text(
    "- Basic & Conditional Probability: Baseline pass rates "
    "(G3 >= 10) are 84.6% in Portuguese vs. 67.1% in Math. "
    "Prior class failures cut pass rates roughly in half "
    "(75.0% to 37.3% in Math; 90.7% to 51.0% in Portuguese). "
    "Studying 5+ hours/week nearly doubles the probability of "
    "an excellent grade (G3 >= 15).\n"

    "- Bayes Theorem Diagnostics: Given a student failed the course, "
    "the posterior probability of having prior failures is 49.0% "
    "in Portuguese (repeat strugglers) vs. 40.0% in Math "
    "(60.0% of failing Math students had zero prior failures).\n"

    "- Confidence Intervals & Hypothesis Tests (alpha = 0.05): "
    "Non-overlapping 95% CIs for Mean G3 (Math [9.96, 10.87] "
    "vs. Portuguese [11.66, 12.16]), Paired T-Test on 382 common "
    "students (t = 9.977, p = 5.56e-21), Two-Proportion Z-Test "
    "on pass rates (z = 6.618, p = 3.65e-11), and Chi-Square "
    "independence tests on past failures (p < 1e-9) all confirm "
    "statistically significant differences.\n"

    "- One-Way ANOVA & Practical Effect Size: Weekly study time "
    "has a statistically significant Medium effect in Portuguese "
    "(F = 15.876, p < 0.0001, eta-squared = 6.9%) but is not "
    "significant in Math (F = 1.728, p = 0.1607, eta-squared = 1.3%). "
    "Mother's education is significant in both subjects "
    "(eta-squared = 5.9% to 6.3%)."
)

# ------------------------------------------------------------
# 11. FINAL KEY FINDINGS AND RECOMMENDATIONS
# ------------------------------------------------------------

pdf.section_title(
    '6. Final Key Findings & Recommendations'
)

pdf.body_text(
    "1. Portuguese outperforms Math across every metric, with a "
    "+2.13 point paired advantage for the same 382 students.\n"

    "2. Early term grades (G1, G2) and zero past failures are the "
    "strongest predictors of final exam success.\n"

    "3. Targeted Interventions: Remedial tutoring for repeat "
    "strugglers addresses nearly half (49.0%) of Portuguese "
    "failures, whereas mid-year check-ins between G1 and G2 are "
    "essential in Math to prevent sudden zero-score dropouts among "
    "first-time students (60.0% of Math failures)."
)

# ------------------------------------------------------------
# 12. EXPORT FINAL PDF
# ------------------------------------------------------------

report_path = os.path.join(
    project_root,
    'AMES_PDS_Project_Report_overview.pdf'
)

pdf.output(report_path)

print("\n" + "=" * 60)
print("SUCCESSFULLY GENERATED PROJECT REPORT!")
print("=" * 60)

print("Report location:", report_path)

print("File size:",
      round(os.path.getsize(report_path) / 1024, 2),
      "KB")

print("=" * 60)
