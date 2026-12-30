!pip install -q fpdf2 beautifulsoup4

import os
import re
import json
import base64
import tempfile
from bs4 import BeautifulSoup
from fpdf import FPDF

project_root = '/content/drive/MyDrive/Colab Notebooks/AMES-PDS_Project'
os.chdir(project_root)

notebook_path = 'AMES-PDS_Project.ipynb'
if not os.path.exists(notebook_path):
    notebook_path = 'uploads/AMES-PDS_Project.ipynb'

def clean_text_for_pdf(text):
    replacements = {
        '—': '-', '–': '-', '’': "'", '‘': "'", '“': '"', '”': '"',
        '≥': '>=', '≤': '<=', '≠': '!=', '±': '+/-', '×': 'x', '÷': '/',
        '→': '->', '≈': '~', '−': '-', '•': '-', '…': '...', '<br>': ' ',
        'α': 'alpha', 'β': 'beta', 'λ': 'lambda', 'μ': 'mu', 'σ': 'sigma',
        'η²': 'eta-sq', 'χ²': 'chi-sq', 'ZᵀZ': 'Z^T Z'
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    text = re.sub(r'\*(.*?)\*', r'\1', text)
    text = text.replace('`', '')
    text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
    return text.encode('latin-1', 'replace').decode('latin-1').strip()

class FullNotebookReportPDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font('Helvetica', 'I', 8.5)
            self.set_text_color(110, 110, 110)
            self.cell(0, 7, 'AMES PDS Project Report | PES University - M.Tech in Data Science & AI (Sem 1)', align='R')
            self.ln(9)

    def footer(self):
        if self.page_no() > 1:
            self.set_y(-14)
            self.set_font('Helvetica', 'I', 8.5)
            self.set_text_color(110, 110, 110)
            self.cell(0, 8, f'Page {self.page_no()}', align='C')

    def draw_styled_table(self, rows):
        """Renders any 2D list of rows cleanly inside the 180mm page width."""
        if not rows:
            return
        self.ln(2)
        num_cols = max(len(r) for r in rows)
        if num_cols == 0:
            return
        # Pad uneven rows
        rows = [r + [''] * (num_cols - len(r)) for r in rows]

        # Adjust font size dynamically for wide tables (e.g., 14-column descriptive stats)
        font_size = 8.0 if num_cols <= 5 else (6.5 if num_cols <= 9 else 5.2)
        line_h = 4.8 if num_cols <= 5 else 4.0
        col_w = 180.0 / num_cols

        for r_idx, r in enumerate(rows):
            # Calculate needed row height based on longest wrapped cell
            self.set_font('Helvetica', 'B' if r_idx == 0 else '', font_size)
            max_lines = 1
            for cell_txt in r:
                txt_w = self.get_string_width(cell_txt) + 2
                needed = max(1, int(txt_w / max(col_w - 1.5, 4)) + 1)
                if needed > max_lines:
                    max_lines = needed
            row_h = max_lines * line_h + 1.5

            if self.get_y() + row_h > 272:
                self.add_page()

            y_start = self.get_y()
            x_start = 15.0

            if r_idx == 0:
                self.set_fill_color(20, 55, 105)
                self.set_text_color(255, 255, 255)
            else:
                self.set_fill_color(246, 249, 253) if r_idx % 2 == 1 else self.set_fill_color(255, 255, 255)
                self.set_text_color(25, 25, 25)

            for c_idx, cell_txt in enumerate(r):
                x_curr = x_start + c_idx * col_w
                self.rect(x_curr, y_start, col_w, row_h, style='DF')
                self.set_xy(x_curr + 0.8, y_start + 0.8)
                self.multi_cell(col_w - 1.6, line_h, cell_txt, border=0, align='L')

            self.set_xy(15.0, y_start + row_h)
        self.ln(3)

    def render_html_table(self, html_str):
        """Extracts pandas DataFrame HTML output and renders it as a native PDF table."""
        soup = BeautifulSoup(html_str, 'html.parser')
        table = soup.find('table')
        if not table:
            return
        rows = []
        for tr in table.find_all('tr'):
            cells = [clean_text_for_pdf(td.get_text(' ', strip=True)) for td in tr.find_all(['th', 'td'])]
            if any(cells):
                rows.append(cells)
        self.draw_styled_table(rows)

    def render_markdown_cell(self, md_source):
        lines = md_source.split('\n')
        table_buffer = []

        def flush_table():
            if not table_buffer:
                return
            rows = []
            for r in table_buffer:
                stripped = r.strip().strip('|')
                cells = [clean_text_for_pdf(c.strip()) for c in stripped.split('|')]
                if all(set(c.replace(' ', '')) <= set('-:') for c in cells):
                    continue
                rows.append(cells)
            self.draw_styled_table(rows)
            table_buffer.clear()

        for line in lines:
            s = line.strip()
            if s.startswith('|') and s.endswith('|'):
                table_buffer.append(s)
                continue
            else:
                flush_table()

            self.set_x(15)
            if not s or s == '---':
                if s == '---':
                    self.set_draw_color(200, 200, 200)
                    self.line(15, self.get_y() + 1, 195, self.get_y() + 1)
                    self.ln(3)
                continue

            clean_line = clean_text_for_pdf(s)

            if s.startswith('# '):
                if self.get_y() > 235:
                    self.add_page()
                self.ln(4)
                self.set_font('Helvetica', 'B', 14)
                self.set_text_color(20, 55, 105)
                self.multi_cell(180, 8, clean_line[2:])
                self.set_draw_color(20, 55, 105)
                self.line(15, self.get_y(), 195, self.get_y())
                self.ln(3)
            elif s.startswith('## '):
                if self.get_y() > 240:
                    self.add_page()
                self.ln(3)
                self.set_font('Helvetica', 'B', 12.5)
                self.set_text_color(25, 65, 115)
                self.multi_cell(180, 7, clean_line[3:])
                self.ln(2)
            elif s.startswith('### ') or s.startswith('#### '):
                if self.get_y() > 245:
                    self.add_page()
                self.ln(2)
                title_txt = clean_line.lstrip('#').strip()
                self.set_font('Helvetica', 'B', 11)
                self.set_text_color(40, 40, 40)
                self.multi_cell(180, 6.5, title_txt)
                self.ln(1.5)
            elif s.startswith('* ') or s.startswith('- '):
                self.set_font('Helvetica', '', 9.8)
                self.set_text_color(30, 30, 30)
                self.set_x(19)
                self.multi_cell(176, 5.5, '- ' + clean_line[2:])
                self.ln(1)
            elif s.startswith('>'):
                self.set_font('Helvetica', 'I', 10)
                self.set_text_color(20, 55, 105)
                self.set_x(20)
                self.multi_cell(172, 6, clean_line.lstrip('>').strip())
                self.ln(2)
            elif s.startswith('$$') and s.endswith('$$'):
                self.set_font('Courier', 'B', 9.5)
                self.set_text_color(50, 50, 50)
                self.multi_cell(180, 6, clean_line.strip('$').strip(), align='C')
                self.ln(2)
            else:
                self.set_font('Helvetica', '', 10)
                self.set_text_color(30, 30, 30)
                self.multi_cell(180, 5.8, clean_line)
                self.ln(1.5)

        flush_table()

pdf = FullNotebookReportPDF()
pdf.set_margins(15, 15, 15)
pdf.set_auto_page_break(auto=True, margin=18)

# ================= COVER PAGE =================
pdf.add_page()
pdf.set_draw_color(20, 55, 105)
pdf.set_line_width(1.2)
pdf.rect(10, 10, 190, 277)
pdf.set_line_width(0.3)
pdf.rect(12, 12, 186, 273)

pdf.ln(22)
pdf.set_font('Helvetica', 'B', 22)
pdf.set_text_color(20, 55, 105)
pdf.cell(0, 12, 'PES UNIVERSITY', align='C', ln=True)

pdf.set_font('Helvetica', 'B', 13)
pdf.set_text_color(70, 70, 70)
pdf.cell(0, 8, 'M.Tech in Data Science and Artificial Intelligence - Semester 1', align='C', ln=True)

pdf.ln(22)
pdf.set_fill_color(240, 244, 250)
pdf.set_draw_color(20, 55, 105)
pdf.rect(22, pdf.get_y(), 166, 36, style='DF')
pdf.ln(6)
pdf.set_font('Helvetica', 'B', 20)
pdf.set_text_color(15, 40, 80)
pdf.cell(0, 11, 'AMES PDS PROJECT REPORT', align='C', ln=True)
pdf.set_font('Helvetica', 'I', 13)
pdf.set_text_color(50, 50, 50)
pdf.cell(0, 9, 'University Examination Result Analysis (UCI Student Performance)', align='C', ln=True)

pdf.ln(24)
pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(20, 55, 105)
pdf.cell(0, 8, 'SUBJECTS COVERED', align='C', ln=True)
pdf.set_font('Helvetica', '', 11.5)
pdf.set_text_color(30, 30, 30)
pdf.cell(0, 7, 'Applied Mathematics & Engineering Statistics (AMES)', align='C', ln=True)
pdf.cell(0, 7, 'Python for Data Science (PDS)', align='C', ln=True)

pdf.ln(26)
pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(20, 55, 105)
pdf.cell(0, 8, 'SUBMITTED BY - TEAM MEMBERS', align='C', ln=True)
pdf.ln(3)
pdf.set_font('Helvetica', 'B', 13)
pdf.set_text_color(20, 20, 20)
pdf.cell(0, 8, '1. Anusha Bhambore', align='C', ln=True)
pdf.cell(0, 8, '2. Bhuvan S', align='C', ln=True)

pdf.ln(32)
pdf.set_font('Helvetica', 'I', 10.5)
pdf.set_text_color(90, 90, 90)
pdf.cell(0, 7, 'Academic Year: 2026-2027 | M.Tech Data Science & AI (Sem 1)', align='C', ln=True)

# ================= PARSE ENTIRE .IPYNB NOTEBOOK =================
pdf.add_page()
with open(notebook_path, 'r', encoding='utf-8') as f:
    nb_data = json.load(f)

temp_files = []
for cell in nb_data.get('cells', list()):
    ctype = cell.get('cell_type')
    src = ''.join(cell.get('source', list()))

    if ctype == 'markdown':
        pdf.render_markdown_cell(src)

    elif ctype == 'code':
        for out in cell.get('outputs', list()):
            # Section headers printed via stdout (e.g., "=== MATH: NUMERICAL SUMMARY ===")
            if out.get('output_type') == 'stream' and out.get('name') == 'stdout':
                txt = ''.join(out.get('text', list())).strip()
                for line in txt.split('\n'):
                    if '===' in line or 'Selected' in line:
                        pdf.set_x(15)
                        pdf.set_font('Helvetica', 'B', 9.5)
                        pdf.set_text_color(20, 55, 105)
                        pdf.multi_cell(180, 5.5, clean_text_for_pdf(line.replace('=', '').strip()))

            data = out.get('data', dict())

            # Render pandas DataFrame HTML tables
            if 'text/html' in data:
                html_val = data['text/html']
                html_str = ''.join(html_val) if isinstance(html_val, list) else html_val
                pdf.render_html_table(html_str)

            # Render matplotlib PNG figures
            if 'image/png' in data:
                img_val = data['image/png']
                img_b64 = ''.join(img_val) if isinstance(img_val, list) else img_val
                tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.png')
                tmp.write(base64.b64decode(img_b64))
                tmp.close()
                temp_files.append(tmp.name)

                if pdf.get_y() > 175:
                    pdf.add_page()
                pdf.image(tmp.name, x=15, w=180)
                pdf.ln(4)

report_path = os.path.join(project_root, 'AMES_PDS_Project_Detailed_Report.pdf')
pdf.output(report_path)

for tf in temp_files:
    if os.path.exists(tf):
        os.remove(tf)

print(f"Successfully generated full report with ALL tables and figures -> {report_path}")
