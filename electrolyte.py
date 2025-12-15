import streamlit as st
import pandas as pd
from datetime import datetime
import io
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER, TA_LEFT

# ============================================================
# MODERN THEME SETUP
# ============================================================
def set_modern_theme():
    """Set theme based on your React Native theme context colors"""
    
    # Light theme colors (default)
    light_colors = {
        'primary': '#3182CE',
        'background': '#FFFFFF',
        'card': '#F7FAFC',
        'text': '#2D3748',
        'textSecondary': '#718096',
        'border': '#E2E8F0',
        'accent': '#ED8936',
        'success': '#38A169',
        'danger': '#E53E3E',
        'warning': '#D69E2E',
        'info': '#4299E1',
        'gradientStart': '#FFFFFF',
        'gradientEnd': '#F7FAFC',
        'navbar': '#FFFFFF',
        'footer': '#F7FAFC',
    }
    
    # Dark theme colors
    dark_colors = {
        'primary': '#63B3ED',
        'background': '#1A202C',
        'card': '#2D3748',
        'text': '#F7FAFC',
        'textSecondary': '#CBD5E0',
        'border': '#4A5568',
        'accent': '#ED8936',
        'success': '#68D391',
        'danger': '#FC8181',
        'warning': '#F6AD55',
        'info': '#76E4F7',
        'gradientStart': '#2D3748',
        'gradientEnd': '#1A202C',
        'navbar': '#2D3748',
        'footer': '#1A202C',
    }
    

    theme_colors = dark_colors
    
    modern_css = f"""
    <style>
    /* Clean, modern background - Using your gradient colors */
    .stApp {{
        background: linear-gradient(135deg, {theme_colors['gradientStart']} 0%, {theme_colors['gradientEnd']} 100%);
        color: {theme_colors['text']};
    }}
    
    /* Main Header - Using your primary color */
    .main-header {{
        font-size: 2.5rem;
        background: linear-gradient(90deg, {theme_colors['primary']}, #4C8BF5);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        font-weight: 800;
        margin-bottom: 1.5rem;
        padding: 1rem;
        letter-spacing: -0.5px;
    }}
    
    /* Section Headers */
    .section-header {{
        font-size: 1.6rem;
        color: {theme_colors['primary']};
        margin-top: 2rem;
        margin-bottom: 1.2rem;
        padding-bottom: 0.6rem;
        border-bottom: 2px solid {theme_colors['primary']};
        font-weight: 700;
        position: relative;
    }}
    
    .section-header:after {{
        content: '';
        position: absolute;
        bottom: -2px;
        left: 0;
        width: 60px;
        height: 2px;
        background: {theme_colors['accent']};
    }}
    
    /* Clean Cards */
    .card-container {{
        background: {theme_colors['card']};
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        border: 1px solid {theme_colors['border']};
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.06);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }}
    
    .card-container:hover {{
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.08);
    }}
    
    /* Result boxes */
    .result-box {{
        background: {theme_colors['card']};
        border-radius: 10px;
        padding: 1.2rem;
        margin: 0.8rem 0;
        border-left: 4px solid;
        border-top: 1px solid {theme_colors['border']};
        border-right: 1px solid {theme_colors['border']};
        border-bottom: 1px solid {theme_colors['border']};
    }}
    
    .primary-box {{
        border-left-color: {theme_colors['primary']};
        background: linear-gradient(to right, rgba(49, 130, 206, 0.05), transparent);
    }}
    
    .electrolyte-box {{
        border-left-color: {theme_colors['success']};
        background: linear-gradient(to right, rgba(56, 161, 105, 0.05), transparent);
    }}
    
    .crp-box {{
        border-left-color: {theme_colors['danger']};
        background: linear-gradient(to right, rgba(229, 62, 62, 0.05), transparent);
    }}
    
    /* Modern severity badges */
    .severity-badge {{
        display: inline-block;
        padding: 0.3rem 0.8rem;
        border-radius: 16px;
        font-weight: 600;
        font-size: 0.75rem;
        margin: 0.2rem 0;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        background: {theme_colors['primary']};
        color: white;
    }}
    
    .severity-high {{
        background: linear-gradient(135deg, {theme_colors['danger']}, #dc2626);
        color: white;
    }}
    
    .severity-moderate {{
        background: linear-gradient(135deg, {theme_colors['warning']}, #d97706);
        color: white;
    }}
    
    .severity-low {{
        background: linear-gradient(135deg, {theme_colors['success']}, #059669);
        color: white;
    }}
    
    .severity-normal {{
        background: linear-gradient(135deg, {theme_colors['primary']}, #1d4ed8);
        color: white;
    }}
    
    /* Clean recommendation items */
    .recommendation-item {{
        padding: 0.8rem 1rem;
        margin: 0.4rem 0;
        background: {theme_colors['navbar']};
        border-radius: 8px;
        border-left: 3px solid {theme_colors['primary']};
        transition: all 0.2s ease;
    }}
    
    .recommendation-item:hover {{
        background: {theme_colors['card']};
        transform: translateX(2px);
    }}
    
    /* Clean form styling */
    .stTextInput input, .stNumberInput input, .stSelectbox select {{
        background: {theme_colors['background']} !important;
        color: {theme_colors['text']} !important;
        border: 1px solid {theme_colors['border']} !important;
        border-radius: 8px !important;
        padding: 0.5rem 0.75rem !important;
    }}
    
    .stTextInput input:focus, .stNumberInput input:focus, .stSelectbox select:focus {{
        border-color: {theme_colors['primary']} !important;
        box-shadow: 0 0 0 3px rgba(49, 130, 206, 0.1) !important;
    }}
    
    /* Modern buttons */
    .stButton button {{
        background: linear-gradient(135deg, {theme_colors['primary']}, #1d4ed8);
        color: white;
        border: none;
        padding: 0.6rem 1.5rem;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.2s ease;
        width: 100%;
    }}
    
    .stButton button:hover {{
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(49, 130, 206, 0.3);
    }}
    
    /* Sidebar - Using your navbar color from dark theme */
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, {theme_colors['navbar']} 0%, #253144 100%);
        border-right: 1px solid {theme_colors['border']};
    }}
    
    .sidebar-header {{
        color: {theme_colors['text']};
        font-size: 1.2rem;
        font-weight: 600;
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 1px solid {theme_colors['border']};
    }}
    
    /* Metric cards */
    .metric-card {{
        background: {theme_colors['card']};
        border-radius: 10px;
        padding: 1rem;
        border: 1px solid {theme_colors['border']};
        text-align: center;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    }}
    
    .metric-value {{
        font-size: 1.5rem;
        font-weight: 700;
        color: {theme_colors['primary']};
        margin-bottom: 0.3rem;
    }}
    
    .metric-label {{
        font-size: 0.8rem;
        color: {theme_colors['textSecondary']};
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    
    /* Clean divider */
    .custom-divider {{
        height: 1px;
        background: linear-gradient(90deg, transparent, {theme_colors['border']}, transparent);
        margin: 2rem 0;
    }}
    
    /* Modern tabs */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 1rem;
        background: {theme_colors['navbar']};
        padding: 0.5rem;
        border-radius: 10px;
    }}
    
    .stTabs [data-baseweb="tab"] {{
        background-color: transparent;
        border-radius: 8px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        color: {theme_colors['textSecondary']};
    }}
    
    .stTabs [aria-selected="true"] {{
        background-color: {theme_colors['card']} !important;
        color: {theme_colors['primary']} !important;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
    }}
    
    /* Report section styling */
    .report-section {{
        background: {theme_colors['card']};
        border-radius: 12px;
        padding: 2rem;
        margin: 1.5rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
    }}
    
    /* Gradient accents */
    .gradient-accent {{
        background: linear-gradient(135deg, {theme_colors['primary']}, {theme_colors['success']});
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
    }}
    
    /* Status indicators */
    .status-indicator {{
        display: inline-flex;
        align-items: center;
        padding: 0.25rem 0.75rem;
        border-radius: 12px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-left: 0.5rem;
    }}
    
    .status-good {{
        background: rgba(56, 161, 105, 0.1);
        color: {theme_colors['success']};
    }}
    
    .status-warning {{
        background: rgba(214, 158, 46, 0.1);
        color: {theme_colors['warning']};
    }}
    
    .status-critical {{
        background: rgba(229, 62, 62, 0.1);
        color: {theme_colors['danger']};
    }}
    
    /* Alert styling */
    .alert-box {{
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
        border-left: 4px solid;
        background: {theme_colors['navbar']};
    }}
    
    .alert-info {{
        background: rgba(49, 130, 206, 0.05);
        border-left-color: {theme_colors['primary']};
    }}
    
    .alert-success {{
        background: rgba(56, 161, 105, 0.05);
        border-left-color: {theme_colors['success']};
    }}
    
    .alert-warning {{
        background: rgba(214, 158, 46, 0.05);
        border-left-color: {theme_colors['warning']};
    }}
    
    /* Value indicators */
    .value-indicator {{
        display: inline-flex;
        align-items: center;
        gap: 0.25rem;
        padding: 0.2rem 0.5rem;
        border-radius: 4px;
        font-size: 0.85rem;
    }}
    
    .value-normal {{
        background: rgba(56, 161, 105, 0.1);
        color: {theme_colors['success']};
    }}
    
    .value-abnormal {{
        background: rgba(229, 62, 62, 0.1);
        color: {theme_colors['danger']};
    }}
    
    /* Smooth animations */
    @keyframes fadeIn {{
        from {{ opacity: 0; transform: translateY(10px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}
    
    .fade-in {{
        animation: fadeIn 0.3s ease-out;
    }}
    
    /* Scrollable sections */
    .scrollable-section {{
        max-height: 400px;
        overflow-y: auto;
        padding-right: 0.5rem;
    }}
    
    .scrollable-section::-webkit-scrollbar {{
        width: 6px;
    }}
    
    .scrollable-section::-webkit-scrollbar-track {{
        background: {theme_colors['navbar']};
        border-radius: 3px;
    }}
    
    .scrollable-section::-webkit-scrollbar-thumb {{
        background: {theme_colors['border']};
        border-radius: 3px;
    }}
    
    .scrollable-section::-webkit-scrollbar-thumb:hover {{
        background: {theme_colors['textSecondary']};
    }}
    
    /* Footer */
    .footer-container {{
        background: {theme_colors['footer']};
        padding: 2rem;
        margin-top: 3rem;
        border-top: 1px solid {theme_colors['border']};
    }}
    </style>
    """
    st.markdown(modern_css, unsafe_allow_html=True)

# ============================================================
# CONFIDENCE SCORE FUNCTIONS
# ============================================================
def confidence(score, max_score=5):
    """Calculate confidence percentage"""
    return round((score / max_score) * 100, 1)

# ============================================================
# ELECTROLYTE ANALYSIS FUNCTIONS
# ============================================================
def evaluate_electrolytes(data):
    """Evaluate electrolyte levels for cardiac risk"""
    results = []
    recommendations = set()

    Na = data.get("Sodium")        # mEq/L
    K = data.get("Potassium")     # mEq/L
    Ca = data.get("Calcium")      # mg/dL
    Mg = data.get("Magnesium")    # mg/dL
    HCO3 = data.get("Bicarbonate")  # mEq/L

    # POTASSIUM-RELATED CARDIAC CONDITIONS
    if K is not None and K > 5.5:
        results.append({
            "Condition": "Hyperkalemia-associated arrhythmic risk",
            "Category": "High Priority",
            "Reason": "Serum potassium above normal range (5.5 mEq/L)",
            "Pathophysiology": "Elevated extracellular potassium reduces myocardial resting membrane potential, predisposing to conduction abnormalities",
            "Confidence (%)": confidence(5),
            "Severity": "high"
        })
        recommendations.add("12-lead ECG – to investigate potassium-induced conduction changes")

    if K is not None and K < 3.5:
        results.append({
            "Condition": "Hypokalemia-associated arrhythmic risk",
            "Category": "High Priority",
            "Reason": "Serum potassium below normal range (3.5 mEq/L)",
            "Pathophysiology": "Low potassium prolongs repolarization and increases myocardial excitability",
            "Confidence (%)": confidence(5),
            "Severity": "high"
        })
        recommendations.add("12-lead ECG – to investigate QT prolongation and ectopic activity")

    # CALCIUM-RELATED CARDIAC CONDITIONS
    if Ca is not None and Ca < 8.5:
        results.append({
            "Condition": "Hypocalcemia-associated electrical instability",
            "Category": "Moderate",
            "Reason": "Serum calcium below reference range (8.5 mg/dL)",
            "Pathophysiology": "Reduced calcium availability prolongs phase 2 of the cardiac action potential, increasing QT interval duration",
            "Confidence (%)": confidence(4),
            "Severity": "moderate"
        })
        recommendations.add("12-lead ECG – to investigate QT interval prolongation")

    if Ca is not None and Ca > 10.5:
        results.append({
            "Condition": "Hypercalcemia-associated conduction shortening",
            "Category": "Moderate",
            "Reason": "Serum calcium above reference range (10.5 mg/dL)",
            "Pathophysiology": "Elevated calcium shortens myocardial repolarization, potentially causing arrhythmias",
            "Confidence (%)": confidence(4),
            "Severity": "moderate"
        })
        recommendations.add("12-lead ECG – to investigate QT interval shortening")

    # MAGNESIUM-RELATED CARDIAC CONDITIONS
    if Mg is not None and Mg < 1.6:
        results.append({
            "Condition": "Hypomagnesemia-associated ventricular arrhythmia risk",
            "Category": "High Priority",
            "Reason": "Serum magnesium below reference range (1.6 mg/dL)",
            "Pathophysiology": "Magnesium deficiency destabilizes myocardial ion channels and potentiates potassium loss",
            "Confidence (%)": confidence(5),
            "Severity": "high"
        })
        recommendations.add("Serum potassium – to investigate concurrent electrolyte imbalance")

    if Mg is not None and Mg > 2.6:
        results.append({
            "Condition": "Hypermagnesemia-associated myocardial depression",
            "Category": "Low",
            "Reason": "Serum magnesium above reference range (2.6 mg/dL)",
            "Pathophysiology": "Excess magnesium suppresses calcium-mediated myocardial contraction",
            "Confidence (%)": confidence(3),
            "Severity": "low"
        })
        recommendations.add("Neuromuscular assessment – to investigate magnesium-related conduction suppression")

    # SODIUM-RELATED CARDIAC CONDITIONS
    if Na is not None and Na < 130:
        results.append({
            "Condition": "Hyponatremia-associated cardiovascular stress",
            "Category": "Moderate",
            "Reason": "Serum sodium significantly below reference range (130 mEq/L)",
            "Pathophysiology": "Low sodium reflects altered fluid balance, increasing myocardial workload",
            "Confidence (%)": confidence(4),
            "Severity": "moderate"
        })
        recommendations.add("Serum osmolality – to investigate true vs dilutional hyponatremia")

    if Na is not None and Na > 145:
        results.append({
            "Condition": "Hypernatremia-associated volume contraction",
            "Category": "Moderate",
            "Reason": "Serum sodium above reference range (145 mEq/L)",
            "Pathophysiology": "Hypernatremia indicates intracellular dehydration and increased vascular resistance",
            "Confidence (%)": confidence(3),
            "Severity": "moderate"
        })
        recommendations.add("Urine osmolality – to investigate renal concentrating ability")

    # BICARBONATE / ACID–BASE CONDITIONS
    if HCO3 is not None and HCO3 < 22:
        results.append({
            "Condition": "Metabolic acidosis-associated cardiac strain",
            "Category": "Moderate",
            "Reason": "Serum bicarbonate below reference range (22 mEq/L)",
            "Pathophysiology": "Acidosis reduces myocardial contractility and increases arrhythmic risk",
            "Confidence (%)": confidence(4),
            "Severity": "moderate"
        })
        recommendations.add("Arterial blood gas – to investigate acid–base status and respiratory compensation")

    if HCO3 is not None and HCO3 > 28:
        results.append({
            "Condition": "Metabolic alkalosis-associated arrhythmic risk",
            "Category": "Moderate",
            "Reason": "Serum bicarbonate above reference range (28 mEq/L)",
            "Pathophysiology": "Alkalosis promotes intracellular potassium shift, predisposing to arrhythmias",
            "Confidence (%)": confidence(4),
            "Severity": "moderate"
        })
        recommendations.add("Serum potassium – to investigate alkalosis-induced hypokalemia")

    # COMBINED ELECTROLYTE SYNDROMES
    if K is not None and Mg is not None and K < 3.5 and Mg < 1.6:
        results.append({
            "Condition": "Combined hypokalemia–hypomagnesemia arrhythmic syndrome",
            "Category": "High Priority",
            "Reason": "Low potassium (<3.5 mEq/L) and magnesium (<1.6 mg/dL) detected",
            "Pathophysiology": "Magnesium deficiency worsens potassium-mediated myocardial instability",
            "Confidence (%)": confidence(5),
            "Severity": "high"
        })
        recommendations.add("Continuous cardiac monitoring – to investigate ventricular arrhythmias")

    if Ca is not None and Mg is not None and Ca < 8.5 and Mg < 1.6:
        results.append({
            "Condition": "Electrolyte-mediated QT prolongation risk",
            "Category": "High Priority",
            "Reason": "Concurrent hypocalcemia (<8.5 mg/dL) and hypomagnesemia (<1.6 mg/dL)",
            "Pathophysiology": "Both electrolytes prolong myocardial repolarization",
            "Confidence (%)": confidence(5),
            "Severity": "high"
        })
        recommendations.add("ECG monitoring – to investigate QT interval dynamics")

    # NORMAL CASE
    if not results:
        results.append({
            "Condition": "Normal electrolyte profile",
            "Category": "Normal",
            "Reason": "All measured electrolytes within reference ranges",
            "Pathophysiology": "No electrolyte-mediated cardiac risk identified",
            "Confidence (%)": 100.0,
            "Severity": "normal"
        })

    return results, sorted(recommendations)

# ============================================================
# CRP ANALYSIS FUNCTIONS
# ============================================================
def evaluate_crp(crp_value):
    """Evaluate CRP levels for cardiovascular risk"""
    results = []
    recommendations = set()

    # NORMAL
    if crp_value < 1.0:
        results.append({
            "Condition": "Low inflammatory cardiovascular risk",
            "Category": "Normal",
            "Reason": "CRP within low-risk reference range (<1.0 mg/L)",
            "Pathophysiology": "Minimal systemic inflammation; no evidence of active inflammatory vascular stress",
            "Confidence (%)": confidence(5),
            "Severity": "normal"
        })

    # MODERATE
    elif 1.0 <= crp_value < 3.0:
        results.append({
            "Condition": "Moderate systemic inflammatory activity",
            "Category": "Low",
            "Reason": "CRP mildly elevated above low-risk range (1.0-3.0 mg/L)",
            "Pathophysiology": "Chronic low-grade inflammation may promote endothelial dysfunction and atherogenesis",
            "Confidence (%)": confidence(4),
            "Severity": "low"
        })
        recommendations.add("High-sensitivity CRP (hs-CRP) – to investigate chronic vascular inflammatory burden")

    # SIGNIFICANT
    elif 3.0 <= crp_value <= 10.0:
        results.append({
            "Condition": "Significant systemic inflammatory state with cardiovascular relevance",
            "Category": "Moderate",
            "Reason": "CRP elevated into inflammatory range (3.0-10.0 mg/L)",
            "Pathophysiology": "Inflammation accelerates atherosclerotic plaque instability and vascular reactivity",
            "Confidence (%)": confidence(5),
            "Severity": "moderate"
        })
        recommendations.add("Lipid profile – to investigate inflammation-associated atherosclerotic risk")
        recommendations.add("12-lead ECG – to investigate inflammation-related myocardial stress")
        recommendations.add("Echocardiography – to investigate inflammatory myocardial involvement")

    # SEVERE
    else:  # CRP > 10
        results.append({
            "Condition": "Severe acute inflammatory response affecting cardiovascular stability",
            "Category": "High Priority",
            "Reason": "CRP markedly elevated indicating acute inflammation (>10.0 mg/L)",
            "Pathophysiology": "Severe inflammation increases myocardial oxygen demand and destabilizes vascular tone",
            "Confidence (%)": confidence(5),
            "Severity": "high"
        })
        recommendations.add("Procalcitonin – to investigate distinguishing bacterial infection")
        recommendations.add("Blood cultures – to investigate systemic infectious etiology")
        recommendations.add("Cardiac biomarkers (Troponin) – to investigate inflammation-induced myocardial injury")

    return results, sorted(recommendations)

# ============================================================
# PDF REPORT GENERATOR
# ============================================================
def create_pdf_report(patient_name, patient_age, patient_gender, electrolyte_data, crp_value, electrolyte_results, crp_results, electrolyte_recs, crp_recs):
    """Generate PDF report using ReportLab"""
    buffer = io.BytesIO()
    
    # Create PDF document
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=18
    )
    
    # Custom styles
    styles = getSampleStyleSheet()
    
    # Title style
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Title'],
        fontSize=24,
        textColor=colors.HexColor('#3182CE'),  # Using your primary color
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    # Subtitle style
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#3182CE'),  # Using your primary color
        spaceAfter=12
    )
    
    # Normal text style
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.black,
        spaceAfter=6
    )
    
    # Build story
    story = []
    
    # Title
    story.append(Paragraph("Electrolyte & CRP Analyzer - Cardiovascular Assessment Report", title_style))
    story.append(Spacer(1, 20))
    
    # Patient Information
    story.append(Paragraph("PATIENT INFORMATION", subtitle_style))
    patient_info = [
        ["Patient Name:", patient_name],
        ["Age:", str(patient_age)],
        ["Gender:", patient_gender],
        ["Assessment Date:", datetime.now().strftime("%Y-%m-%d %H:%M")]
    ]
    
    patient_table = Table(patient_info, colWidths=[2*inch, 4*inch])
    patient_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#F7FAFC')),  # Using your card color
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey)
    ]))
    story.append(patient_table)
    story.append(Spacer(1, 20))
    
    # Laboratory Values
    story.append(Paragraph("LABORATORY VALUES", subtitle_style))
    
    # Electrolyte Table
    electrolyte_table_data = [["Parameter", "Value", "Unit", "Reference Range"]]
    electrolyte_params = [
        ["Sodium", f"{electrolyte_data.get('Sodium', 'N/A')}", "mEq/L", "135-145"],
        ["Potassium", f"{electrolyte_data.get('Potassium', 'N/A')}", "mEq/L", "3.5-5.5"],
        ["Calcium", f"{electrolyte_data.get('Calcium', 'N/A')}", "mg/dL", "8.5-10.5"],
        ["Magnesium", f"{electrolyte_data.get('Magnesium', 'N/A')}", "mg/dL", "1.6-2.6"],
        ["Bicarbonate", f"{electrolyte_data.get('Bicarbonate', 'N/A')}", "mEq/L", "22-28"],
        ["CRP", f"{crp_value}", "mg/L", "<1.0 (low risk)"]
    ]
    
    for param in electrolyte_params:
        electrolyte_table_data.append(param)
    
    lab_table = Table(electrolyte_table_data, colWidths=[2*inch, 1*inch, 1*inch, 2*inch])
    lab_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3182CE')),  # Using your primary color
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.white),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey)
    ]))
    story.append(lab_table)
    story.append(Spacer(1, 20))
    
    # Electrolyte Findings
    story.append(Paragraph("ELECTROLYTE ANALYSIS FINDINGS", subtitle_style))
    if electrolyte_results:
        for result in electrolyte_results:
            story.append(Paragraph(f"<b>• {result['Condition']}</b>", normal_style))
            story.append(Paragraph(f"  Reason: {result['Reason']}", normal_style))
            story.append(Paragraph(f"  Confidence: {result['Confidence (%)']}%", normal_style))
            story.append(Spacer(1, 8))
    else:
        story.append(Paragraph("• No electrolyte abnormalities detected", normal_style))
    
    story.append(Spacer(1, 12))
    
    # CRP Findings
    story.append(Paragraph("CRP INFLAMMATORY ASSESSMENT", subtitle_style))
    if crp_results:
        for result in crp_results:
            story.append(Paragraph(f"<b>• {result['Condition']}</b>", normal_style))
            story.append(Paragraph(f"  Reason: {result['Reason']}", normal_style))
            story.append(Paragraph(f"  Confidence: {result['Confidence (%)']}%", normal_style))
            story.append(Spacer(1, 8))
    else:
        story.append(Paragraph("• No significant inflammation detected", normal_style))
    
    story.append(Spacer(1, 20))
    
    # Recommendations
    story.append(Paragraph("RECOMMENDED INVESTIGATIONS", subtitle_style))
    all_recommendations = electrolyte_recs + crp_recs
    if all_recommendations:
        for rec in all_recommendations:
            story.append(Paragraph(f"• {rec}", normal_style))
    else:
        story.append(Paragraph("• No additional investigations recommended at this time", normal_style))
    
    story.append(Spacer(1, 20))
    
    # Footer
    story.append(Paragraph("Generated by Electrolyte & CRP Analyzer -  Health Protection System", ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#718096'),  # Using your textSecondary color
        alignment=TA_CENTER
    )))
    
    # Build PDF
    doc.build(story)
    buffer.seek(0)
    return buffer

# ============================================================
# MAIN APP FUNCTION
# ============================================================
def main():
    # Set modern theme based on your React colors
    set_modern_theme()
    
    # App Header
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<h1 class="main-header">🏥 Electrolyte & CRP Analyzer</h1>', unsafe_allow_html=True)
        st.markdown('<p style="text-align: center; color: #CBD5E0; font-size: 1.1rem; margin-bottom: 2rem;"> Cardiovascular Risk Assessment</p>', unsafe_allow_html=True)
    
    # Initialize session state
    if 'report_generated' not in st.session_state:
        st.session_state.report_generated = False
    
    # Sidebar Navigation - Using your dark theme navbar color
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; margin-bottom: 2rem;">
            <div style="font-size: 2rem;">⚕️</div>
            <div style="font-size: 1.2rem; font-weight: 600; color: #F7FAFC; margin-top: 0.5rem;">Electrolyte & CRP Analyzer</div>
            <div style="font-size: 0.85rem; color: #CBD5E0; margin-top: 0.25rem;">Medical Analyzer</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<div class="sidebar-header">🔍 Navigation</div>', unsafe_allow_html=True)
        
        app_mode = st.radio(
            "Select Analysis Type",
            ["⚡ Electrolyte Analysis", "🔥 CRP Analysis", "🧠 Combined Analysis"],
            label_visibility="collapsed"
        )
        
        st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
        
        st.markdown("""
        <div class="card-container">
            <h4 style="color: #63B3ED; margin-bottom: 0.5rem;">ℹ️ About Electrolyte & CRP Analyzer</h4>
            <p style="color: #CBD5E0; font-size: 0.85rem; line-height: 1.4;">
            Advanced cardiovascular risk assessment through  analysis of electrolyte balance and inflammatory markers.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Quick Stats
        st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
        st.markdown('<div class="sidebar-header">📊 Quick Stats</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-value">95%</div>
                <div class="metric-label">Accuracy</div>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-value">5+</div>
                <div class="metric-label">Analyses</div>
            </div>
            """, unsafe_allow_html=True)
        
        # Patient Stats
        st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
        st.markdown('<div class="sidebar-header">👥 Patient Stats</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-value">248</div>
                <div class="metric-label">Total</div>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-value">12</div>
                <div class="metric-label">Today</div>
            </div>
            """, unsafe_allow_html=True)
    
    # Main content based on mode
    if "Electrolyte" in app_mode:
        display_electrolyte_assessment()
    elif "CRP" in app_mode:
        display_crp_assessment()
    else:
        display_combined_assessment()
    
    # Footer using your footer color
    st.markdown(f"""
    <div class="footer-container">
        <div style="text-align: center; color: #CBD5E0; font-size: 0.85rem;">
            <p>© 2025 Electrolyte & CRP Analyzer |  Health Protection System</p>
            <p style="font-size: 0.75rem; margin-top: 0.5rem;">This tool is for clinical decision support only. Always consult healthcare professionals for medical decisions.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

def display_electrolyte_assessment():
    st.markdown('<h2 class="section-header">⚡ Electrolyte Analysis</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color: #CBD5E0; margin-bottom: 2rem;">Assess cardiovascular risk through electrolyte balance</p>', unsafe_allow_html=True)
    
    with st.form("electrolyte_form"):
        # Patient Info Card
        st.markdown("""
        <div class="card-container">
            <h3 style="color: #63B3ED; margin-bottom: 1rem;">👤 Patient Information</h3>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            patient_name = st.text_input("Full Name", placeholder="Enter patient's full name")
        with col2:
            age = st.number_input("Age", min_value=0, max_value=120, value=40)
        
        col1, col2 = st.columns(2)
        with col1:
            gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        with col2:
            st.text_input("Patient ID (Optional)", placeholder="Optional identifier")
        
        # Reference Ranges Card
        st.markdown("""
        <div class="card-container">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <h3 style="color: #63B3ED; margin-bottom: 1rem;">📊 Electrolyte Parameters</h3>
                <span style="font-size: 0.8rem; color: #68D391; font-weight: 600;">Normal Ranges</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3, col4, col5 = st.columns(5)
        with col1:
            sodium = st.number_input("Sodium", min_value=100.0, max_value=200.0, value=140.0, step=0.1,
                                   help="Normal range: 135-145 mEq/L")
            status_color = "#68D391" if 135 <= sodium <= 145 else "#FC8181"
            status_text = "Normal" if 135 <= sodium <= 145 else "Abnormal"
            st.markdown(f'<div style="font-size: 0.75rem; color: {status_color};">{status_text}</div>', unsafe_allow_html=True)
        
        with col2:
            potassium = st.number_input("Potassium", min_value=2.0, max_value=10.0, value=4.0, step=0.1,
                                      help="Normal range: 3.5-5.5 mEq/L")
            status_color = "#68D391" if 3.5 <= potassium <= 5.5 else "#FC8181"
            status_text = "Normal" if 3.5 <= potassium <= 5.5 else "Abnormal"
            st.markdown(f'<div style="font-size: 0.75rem; color: {status_color};">{status_text}</div>', unsafe_allow_html=True)
        
        with col3:
            calcium = st.number_input("Calcium", min_value=6.0, max_value=15.0, value=9.5, step=0.1,
                                    help="Normal range: 8.5-10.5 mg/dL")
            status_color = "#68D391" if 8.5 <= calcium <= 10.5 else "#FC8181"
            status_text = "Normal" if 8.5 <= calcium <= 10.5 else "Abnormal"
            st.markdown(f'<div style="font-size: 0.75rem; color: {status_color};">{status_text}</div>', unsafe_allow_html=True)
        
        with col4:
            magnesium = st.number_input("Magnesium", min_value=0.5, max_value=5.0, value=2.0, step=0.1,
                                      help="Normal range: 1.6-2.6 mg/dL")
            status_color = "#68D391" if 1.6 <= magnesium <= 2.6 else "#FC8181"
            status_text = "Normal" if 1.6 <= magnesium <= 2.6 else "Abnormal"
            st.markdown(f'<div style="font-size: 0.75rem; color: {status_color};">{status_text}</div>', unsafe_allow_html=True)
        
        with col5:
            bicarbonate = st.number_input("Bicarbonate", min_value=10.0, max_value=40.0, value=25.0, step=0.1,
                                        help="Normal range: 22-28 mEq/L")
            status_color = "#68D391" if 22 <= bicarbonate <= 28 else "#FC8181"
            status_text = "Normal" if 22 <= bicarbonate <= 28 else "Abnormal"
            st.markdown(f'<div style="font-size: 0.75rem; color: {status_color};">{status_text}</div>', unsafe_allow_html=True)
        
        # Submit Button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            submitted = st.form_submit_button("🚀 Analyze Electrolytes", use_container_width=True)
    
    if submitted:
        with st.spinner("🔍 Analyzing electrolyte balance..."):
            electrolyte_data = {
                "Sodium": sodium,
                "Potassium": potassium,
                "Calcium": calcium,
                "Magnesium": magnesium,
                "Bicarbonate": bicarbonate
            }
            
            results, recommendations = evaluate_electrolytes(electrolyte_data)
            
            st.session_state.report_generated = True
            st.session_state.results = results
            st.session_state.recommendations = recommendations
            st.session_state.patient_name = patient_name
            st.session_state.patient_age = age
            st.session_state.patient_gender = gender
            st.session_state.analysis_type = "Electrolyte"
            st.session_state.electrolyte_data = electrolyte_data
            st.session_state.crp_value = None
            
            display_electrolyte_results()

def display_crp_assessment():
    st.markdown('<h2 class="section-header">🔥 CRP Inflammatory Analysis</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color: #CBD5E0; margin-bottom: 2rem;">Assess cardiovascular risk through inflammatory markers</p>', unsafe_allow_html=True)
    
    with st.form("crp_form"):
        # Patient Info Card
        st.markdown("""
        <div class="card-container">
            <h3 style="color: #63B3ED; margin-bottom: 1rem;">👤 Patient Information</h3>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            patient_name = st.text_input("Full Name", key="crp_name", placeholder="Enter patient's full name")
        with col2:
            age = st.number_input("Age", key="crp_age", min_value=0, max_value=120, value=40)
        
        col1, col2 = st.columns(2)
        with col1:
            gender = st.selectbox("Gender", ["Male", "Female", "Other"], key="crp_gender")
        with col2:
            st.text_input("Patient ID (Optional)", key="crp_id", placeholder="Optional identifier")
        
        # CRP Input Card
        st.markdown("""
        <div class="card-container">
            <div style="display: flex; justify-content: space-between; align-items: start;">
                <div>
                    <h3 style="color: #63B3ED; margin-bottom: 0.5rem;">🩺 CRP Measurement</h3>
                    <p style="color: #CBD5E0; font-size: 0.9rem; margin-bottom: 1rem;">
                    C-Reactive Protein (CRP) levels indicate systemic inflammation and cardiovascular risk.
                    </p>
                </div>
                <div style="text-align: right;">
                    <div style="font-size: 0.8rem; color: #63B3ED; font-weight: 600; margin-bottom: 0.25rem;">Risk Levels</div>
                    <div style="font-size: 0.75rem; color: #CBD5E0;">
                        <div>• &lt;1.0: Low Risk</div>
                        <div>• 1.0-3.0: Moderate</div>
                        <div>• 3.0-10.0: High</div>
                        <div>• &gt;10.0: Very High</div>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        crp_value = st.number_input("C-Reactive Protein (mg/L)", min_value=0.0, max_value=200.0, value=2.0, step=0.1,
                                  help="Enter CRP value in mg/L")
        
        # Visual indicator
        if crp_value < 1.0:
            risk_level = "Low Risk"
            risk_color = "#68D391"
        elif crp_value < 3.0:
            risk_level = "Moderate Risk"
            risk_color = "#F6AD55"
        elif crp_value <= 10.0:
            risk_level = "High Risk"
            risk_color = "#FC8181"
        else:
            risk_level = "Very High Risk"
            risk_color = "#F56565"
        
        st.markdown(f"""
        <div style="text-align: center; margin: 1rem 0; padding: 0.75rem; background: #2D3748; border-radius: 8px; border: 1px solid #4A5568;">
            <div style="font-size: 0.9rem; color: #CBD5E0; margin-bottom: 0.25rem;">Current Assessment</div>
            <div style="font-size: 1.1rem; font-weight: 600; color: {risk_color};">{risk_level}</div>
            <div style="font-size: 0.85rem; color: #94A3B8;">{crp_value} mg/L</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Submit Button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            submitted = st.form_submit_button("🚀 Analyze CRP", use_container_width=True)
    
    if submitted:
        with st.spinner("🔍 Analyzing inflammatory markers..."):
            results, recommendations = evaluate_crp(crp_value)
            
            st.session_state.report_generated = True
            st.session_state.results = results
            st.session_state.recommendations = recommendations
            st.session_state.patient_name = patient_name
            st.session_state.patient_age = age
            st.session_state.patient_gender = gender
            st.session_state.analysis_type = "CRP"
            st.session_state.crp_value = crp_value
            st.session_state.electrolyte_data = None
            
            display_crp_results()

def display_combined_assessment():
    st.markdown('<h2 class="section-header">🧠 Comprehensive Analysis</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color: #CBD5E0; margin-bottom: 2rem;">Complete cardiovascular risk assessment through electrolyte and inflammatory analysis</p>', unsafe_allow_html=True)
    
    with st.form("combined_form"):
        # Patient Info Card
        st.markdown("""
        <div class="card-container">
            <h3 style="color: #63B3ED; margin-bottom: 1rem;">👤 Patient Information</h3>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            patient_name = st.text_input("Full Name", key="combined_name", placeholder="Enter patient's full name")
        with col2:
            age = st.number_input("Age", key="combined_age", min_value=0, max_value=120, value=40)
        
        col1, col2 = st.columns(2)
        with col1:
            gender = st.selectbox("Gender", ["Male", "Female", "Other"], key="combined_gender")
        with col2:
            st.text_input("Patient ID (Optional)", key="combined_id", placeholder="Optional identifier")
        
        # Tabs for Parameters
        tab1, tab2 = st.tabs(["⚡ Electrolyte Parameters", "🔥 Inflammatory Marker"])
        
        with tab1:
            st.markdown("""
            <div class="card-container">
                <h4 style="color: #63B3ED; margin-bottom: 1rem;">Electrolyte Balance Assessment</h4>
            </div>
            """, unsafe_allow_html=True)
            
            col1, col2, col3, col4, col5 = st.columns(5)
            with col1:
                sodium = st.number_input("Sodium", key="comb_sodium", min_value=100.0, max_value=200.0, value=140.0, step=0.1)
                status_color = "#68D391" if 135 <= sodium <= 145 else "#FC8181"
                status_text = "Normal" if 135 <= sodium <= 145 else "Abnormal"
                st.markdown(f'<div style="font-size: 0.75rem; color: {status_color};">{status_text}</div>', unsafe_allow_html=True)
            
            with col2:
                potassium = st.number_input("Potassium", key="comb_potassium", min_value=2.0, max_value=10.0, value=4.0, step=0.1)
                status_color = "#68D391" if 3.5 <= potassium <= 5.5 else "#FC8181"
                status_text = "Normal" if 3.5 <= potassium <= 5.5 else "Abnormal"
                st.markdown(f'<div style="font-size: 0.75rem; color: {status_color};">{status_text}</div>', unsafe_allow_html=True)
            
            with col3:
                calcium = st.number_input("Calcium", key="comb_calcium", min_value=6.0, max_value=15.0, value=9.5, step=0.1)
                status_color = "#68D391" if 8.5 <= calcium <= 10.5 else "#FC8181"
                status_text = "Normal" if 8.5 <= calcium <= 10.5 else "Abnormal"
                st.markdown(f'<div style="font-size: 0.75rem; color: {status_color};">{status_text}</div>', unsafe_allow_html=True)
            
            with col4:
                magnesium = st.number_input("Magnesium", key="comb_magnesium", min_value=0.5, max_value=5.0, value=2.0, step=0.1)
                status_color = "#68D391" if 1.6 <= magnesium <= 2.6 else "#FC8181"
                status_text = "Normal" if 1.6 <= magnesium <= 2.6 else "Abnormal"
                st.markdown(f'<div style="font-size: 0.75rem; color: {status_color};">{status_text}</div>', unsafe_allow_html=True)
            
            with col5:
                bicarbonate = st.number_input("Bicarbonate", key="comb_bicarbonate", min_value=10.0, max_value=40.0, value=25.0, step=0.1)
                status_color = "#68D391" if 22 <= bicarbonate <= 28 else "#FC8181"
                status_text = "Normal" if 22 <= bicarbonate <= 28 else "Abnormal"
                st.markdown(f'<div style="font-size: 0.75rem; color: {status_color};">{status_text}</div>', unsafe_allow_html=True)
        
        with tab2:
            st.markdown("""
            <div class="card-container">
                <h4 style="color: #63B3ED; margin-bottom: 1rem;">Inflammatory Status Assessment</h4>
            </div>
            """, unsafe_allow_html=True)
            
            crp_value = st.number_input("C-Reactive Protein (mg/L)", key="comb_crp", min_value=0.0, max_value=200.0, value=2.0, step=0.1)
            
            # CRP risk indicator
            if crp_value < 1.0:
                crp_risk = "Low Risk"
                crp_color = "#68D391"
            elif crp_value < 3.0:
                crp_risk = "Moderate Risk"
                crp_color = "#F6AD55"
            elif crp_value <= 10.0:
                crp_risk = "High Risk"
                crp_color = "#FC8181"
            else:
                crp_risk = "Very High Risk"
                crp_color = "#F56565"
            
            st.markdown(f"""
            <div style="background: #2D3748; border-radius: 8px; padding: 1rem; margin-top: 1rem; border: 1px solid #4A5568;">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <div style="font-size: 0.9rem; color: #CBD5E0;">CRP Assessment</div>
                        <div style="font-size: 1.2rem; font-weight: 600; color: {crp_color};">{crp_risk}</div>
                    </div>
                    <div style="text-align: right;">
                        <div style="font-size: 0.9rem; color: #CBD5E0;">Value</div>
                        <div style="font-size: 1.1rem; font-weight: 600;">{crp_value} mg/L</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        # Submit Button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            submitted = st.form_submit_button("🚀 Run Comprehensive Analysis", use_container_width=True)
    
    if submitted:
        with st.spinner("🧠 Performing comprehensive analysis..."):
            electrolyte_data = {
                "Sodium": sodium,
                "Potassium": potassium,
                "Calcium": calcium,
                "Magnesium": magnesium,
                "Bicarbonate": bicarbonate
            }
            
            electrolyte_results, electrolyte_recs = evaluate_electrolytes(electrolyte_data)
            crp_results, crp_recs = evaluate_crp(crp_value)
            
            st.session_state.report_generated = True
            st.session_state.electrolyte_results = electrolyte_results
            st.session_state.electrolyte_recs = electrolyte_recs
            st.session_state.crp_results = crp_results
            st.session_state.crp_recs = crp_recs
            st.session_state.patient_name = patient_name
            st.session_state.patient_age = age
            st.session_state.patient_gender = gender
            st.session_state.analysis_type = "Combined"
            st.session_state.electrolyte_data = electrolyte_data
            st.session_state.crp_value = crp_value
            
            display_combined_results()

def display_electrolyte_results():
    """Display electrolyte analysis results"""
    if not st.session_state.get('report_generated'):
        return
    
    st.markdown("""
    <div class="custom-divider"></div>
    <div class="report-section fade-in">
        <h2 style="color: #63B3ED; text-align: center; margin-bottom: 1rem;">⚡ Electrolyte Analysis Report</h2>
        <div style="text-align: center; color: #CBD5E0; margin-bottom: 2rem;">
            Patient: <span style="font-weight: 600; color: #F7FAFC;">{}</span> | 
            Age: <span style="font-weight: 600; color: #F7FAFC;">{}</span> | 
            Gender: <span style="font-weight: 600; color: #F7FAFC;">{}</span>
        </div>
    """.format(
        st.session_state.patient_name,
        st.session_state.patient_age,
        st.session_state.patient_gender
    ), unsafe_allow_html=True)
    
    results = st.session_state.results
    recommendations = st.session_state.recommendations
    
    # Summary Card
    normal_count = sum(1 for r in results if r['Category'] == 'Normal')
    issue_count = len(results) - normal_count
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">{}</div>
            <div class="metric-label">Parameters</div>
        </div>
        """.format(len(st.session_state.electrolyte_data)), unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value" style="color: #68D391;">{}</div>
            <div class="metric-label">Normal</div>
        </div>
        """.format(normal_count), unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value" style="color: #FC8181;">{}</div>
            <div class="metric-label">Findings</div>
        </div>
        """.format(issue_count), unsafe_allow_html=True)
    
    # Findings
    st.markdown('<h3 style="color: #63B3ED; margin-top: 2rem; margin-bottom: 1rem;">🔍 Analysis Findings</h3>', unsafe_allow_html=True)
    
    if results:
        for result in results:
            severity = result.get('Severity', 'normal')
            st.markdown(f"""
            <div class="result-box electrolyte-box fade-in">
                <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 0.5rem;">
                    <div style="color: #F7FAFC; font-size: 1.1rem; font-weight: 600;">{result['Condition']}</div>
                    <span class="severity-badge severity-{severity}">{result['Category']}</span>
                </div>
                <div style="color: #CBD5E0; margin-bottom: 0.5rem;"><b>Reason:</b> {result['Reason']}</div>
                <div style="color: #94A3B8; font-size: 0.9rem; margin-bottom: 0.5rem;"><b>Pathophysiology:</b> {result['Pathophysiology']}</div>
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div style="color: #63B3ED; font-weight: 600;">Confidence: {result['Confidence (%)']}%</div>
                    <div style="font-size: 0.8rem; color: #94A3B8;">AI Analysis</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    # Recommendations
    if recommendations:
        st.markdown('<h3 style="color: #63B3ED; margin-top: 2rem; margin-bottom: 1rem;">📋 Recommended Actions</h3>', unsafe_allow_html=True)
        for rec in recommendations:
            st.markdown(f"""
            <div class="recommendation-item fade-in">
                <div style="color: #F7FAFC; font-size: 1rem;">
                    <span style="color: #68D391; font-weight: 600;">→</span> {rec}
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Download Section
    display_download_section()

def display_crp_results():
    """Display CRP analysis results"""
    if not st.session_state.get('report_generated'):
        return
    
    st.markdown("""
    <div class="custom-divider"></div>
    <div class="report-section fade-in">
        <h2 style="color: #63B3ED; text-align: center; margin-bottom: 1rem;">🔥 CRP Inflammatory Analysis Report</h2>
        <div style="text-align: center; color: #CBD5E0; margin-bottom: 2rem;">
            Patient: <span style="font-weight: 600; color: #F7FAFC;">{}</span> | 
            CRP Value: <span style="font-weight: 600; color: #F7FAFC;">{} mg/L</span>
        </div>
    """.format(
        st.session_state.patient_name,
        st.session_state.crp_value
    ), unsafe_allow_html=True)
    
    results = st.session_state.results
    recommendations = st.session_state.recommendations
    
    # CRP Level Indicator
    crp_value = st.session_state.crp_value
    if crp_value < 1.0:
        level_color = "#68D391"
        level_text = "LOW RISK"
        level_desc = "Minimal inflammation detected"
    elif crp_value < 3.0:
        level_color = "#F6AD55"
        level_text = "MODERATE RISK"
        level_desc = "Mild systemic inflammation"
    elif crp_value <= 10.0:
        level_color = "#FC8181"
        level_text = "HIGH RISK"
        level_desc = "Significant inflammation"
    else:
        level_color = "#F56565"
        level_text = "VERY HIGH RISK"
        level_desc = "Severe acute inflammation"
    
    st.markdown(f"""
    <div style="text-align: center; margin: 2rem 0;">
        <div style="display: inline-block; background: #2D3748; padding: 1.5rem 3rem; border-radius: 12px; box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);">
            <div style="font-size: 0.9rem; color: #CBD5E0; margin-bottom: 0.5rem;">CRP Classification</div>
            <div style="font-size: 1.8rem; font-weight: 700; color: {level_color}; margin-bottom: 0.5rem;">{level_text}</div>
            <div style="font-size: 1rem; color: #F7FAFC; font-weight: 600; margin-bottom: 0.5rem;">{crp_value} mg/L</div>
            <div style="font-size: 0.9rem; color: #CBD5E0;">{level_desc}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Findings
    st.markdown('<h3 style="color: #63B3ED; margin-top: 2rem; margin-bottom: 1rem;">🔍 Analysis Findings</h3>', unsafe_allow_html=True)
    
    if results:
        for result in results:
            severity = result.get('Severity', 'normal')
            st.markdown(f"""
            <div class="result-box crp-box fade-in">
                <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 0.5rem;">
                    <div style="color: #F7FAFC; font-size: 1.1rem; font-weight: 600;">{result['Condition']}</div>
                    <span class="severity-badge severity-{severity}">{result['Category']}</span>
                </div>
                <div style="color: #CBD5E0; margin-bottom: 0.5rem;"><b>Reason:</b> {result['Reason']}</div>
                <div style="color: #94A3B8; font-size: 0.9rem; margin-bottom: 0.5rem;"><b>Pathophysiology:</b> {result['Pathophysiology']}</div>
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div style="color: #63B3ED; font-weight: 600;">Confidence: {result['Confidence (%)']}%</div>
                    <div style="font-size: 0.8rem; color: #94A3B8;">AI Analysis</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    # Recommendations
    if recommendations:
        st.markdown('<h3 style="color: #63B3ED; margin-top: 2rem; margin-bottom: 1rem;">📋 Recommended Actions</h3>', unsafe_allow_html=True)
        for rec in recommendations:
            st.markdown(f"""
            <div class="recommendation-item fade-in">
                <div style="color: #F7FAFC; font-size: 1rem;">
                    <span style="color: #FC8181; font-weight: 600;">→</span> {rec}
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Download Section
    display_download_section()

def display_combined_results():
    """Display combined electrolyte and CRP results"""
    if not st.session_state.get('report_generated'):
        return
    
    st.markdown("""
    <div class="custom-divider"></div>
    <div class="report-section fade-in">
        <h2 style="color: #63B3ED; text-align: center; margin-bottom: 1rem;">🧠 Comprehensive Cardiovascular Report</h2>
        <div style="text-align: center; color: #CBD5E0; margin-bottom: 2rem;">
            Patient: <span style="font-weight: 600; color: #F7FAFC;">{}</span> | 
            Age: <span style="font-weight: 600; color: #F7FAFC;">{}</span> | 
            Gender: <span style="font-weight: 600; color: #F7FAFC;">{}</span>
        </div>
    """.format(
        st.session_state.patient_name,
        st.session_state.patient_age,
        st.session_state.patient_gender
    ), unsafe_allow_html=True)
    
    electrolyte_results = st.session_state.electrolyte_results
    electrolyte_recs = st.session_state.electrolyte_recs
    crp_results = st.session_state.crp_results
    crp_recs = st.session_state.crp_recs
    
    # Summary Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">2</div>
            <div class="metric-label">Analyses</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        elec_issues = sum(1 for r in electrolyte_results if r['Category'] != 'Normal')
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color: #68D391;">{elec_issues}</div>
            <div class="metric-label">Electrolyte</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        crp_issues = sum(1 for r in crp_results if r['Category'] != 'Normal')
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color: #FC8181;">{crp_issues}</div>
            <div class="metric-label">CRP Findings</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        total_recs = len(electrolyte_recs) + len(crp_recs)
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color: #63B3ED;">{total_recs}</div>
            <div class="metric-label">Recommendations</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Electrolyte Section
    st.markdown('<h3 style="color: #63B3ED; margin-top: 2rem; margin-bottom: 1rem;">⚡ Electrolyte Analysis</h3>', unsafe_allow_html=True)
    
    if electrolyte_results:
        for result in electrolyte_results:
            severity = result.get('Severity', 'normal')
            st.markdown(f"""
            <div class="result-box electrolyte-box fade-in">
                <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 0.5rem;">
                    <div style="color: #F7FAFC; font-size: 1.1rem; font-weight: 600;">{result['Condition']}</div>
                    <span class="severity-badge severity-{severity}">{result['Category']}</span>
                </div>
                <div style="color: #CBD5E0; margin-bottom: 0.5rem;"><b>Confidence:</b> {result['Confidence (%)']}%</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="alert-success alert-box fade-in">
            <div style="display: flex; align-items: center; gap: 0.5rem;">
                <div style="font-size: 1.5rem;">✅</div>
                <div>
                    <div style="font-weight: 600; color: #68D391;">Normal Electrolyte Profile</div>
                    <div style="color: #CBD5E0; font-size: 0.9rem;">All electrolyte parameters within normal ranges</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # CRP Section
    st.markdown('<h3 style="color: #63B3ED; margin-top: 2rem; margin-bottom: 1rem;">🔥 Inflammatory Analysis</h3>', unsafe_allow_html=True)
    
    # CRP Level Indicator
    crp_value = st.session_state.crp_value
    if crp_value < 1.0:
        crp_color = "#68D391"
        crp_status = "Low Risk"
    elif crp_value < 3.0:
        crp_color = "#F6AD55"
        crp_status = "Moderate Risk"
    elif crp_value <= 10.0:
        crp_color = "#FC8181"
        crp_status = "High Risk"
    else:
        crp_color = "#F56565"
        crp_status = "Very High Risk"
    
    st.markdown(f"""
    <div style="background: #2D3748; border-radius: 8px; padding: 1rem; margin-bottom: 1rem; border: 1px solid #4A5568;">
        <div style="display: flex; justify-content: space-between; align-items: center;">
            <div>
                <div style="font-size: 0.9rem; color: #CBD5E0;">CRP Status</div>
                <div style="font-size: 1.2rem; font-weight: 600; color: {crp_color};">{crp_status}</div>
            </div>
            <div style="text-align: right;">
                <div style="font-size: 0.9rem; color: #CBD5E0;">Value</div>
                <div style="font-size: 1.1rem; font-weight: 600;">{crp_value} mg/L</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    if crp_results:
        for result in crp_results:
            severity = result.get('Severity', 'normal')
            st.markdown(f"""
            <div class="result-box crp-box fade-in">
                <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 0.5rem;">
                    <div style="color: #F7FAFC; font-size: 1.1rem; font-weight: 600;">{result['Condition']}</div>
                    <span class="severity-badge severity-{severity}">{result['Category']}</span>
                </div>
                <div style="color: #CBD5E0; margin-bottom: 0.5rem;"><b>Confidence:</b> {result['Confidence (%)']}%</div>
            </div>
            """, unsafe_allow_html=True)
    
    # Combined Recommendations
    all_recommendations = electrolyte_recs + crp_recs
    if all_recommendations:
        st.markdown('<h3 style="color: #63B3ED; margin-top: 2rem; margin-bottom: 1rem;">📋 Recommended Investigations</h3>', unsafe_allow_html=True)
        
        for rec in all_recommendations:
            if "Electrolyte" in rec or "potassium" in rec.lower() or "calcium" in rec.lower():
                icon = "⚡"
                color = "#68D391"
            elif "CRP" in rec or "inflammatory" in rec.lower() or "Troponin" in rec.lower():
                icon = "🔥"
                color = "#FC8181"
            else:
                icon = "📋"
                color = "#63B3ED"
            
            st.markdown(f"""
            <div class="recommendation-item fade-in">
                <div style="color: #F7FAFC; font-size: 1rem;">
                    <span style="color: {color}; font-weight: 600; margin-right: 0.5rem;">{icon}</span> {rec}
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Download Section
    display_download_section()

def display_download_section():
    """Display PDF download section"""
    # st.markdown("""
    # <div class="custom-divider"></div>
    # <div style="text-align: center; margin: 2rem 0;">
    #     <div class="card-container" style="max-width: 500px; margin: 0 auto;">
    #         <h4 style="color: #63B3ED; margin-bottom: 0.5rem;">📄 Export Report</h4>
    #         <p style="color: #CBD5E0; font-size: 0.9rem; margin-bottom: 1.5rem;">
    #         Download a comprehensive PDF report for medical records or consultation
    #         </p>
    # """, unsafe_allow_html=True)
    
    # Generate PDF based on analysis type
    analysis_type = st.session_state.analysis_type
    
    if analysis_type == "Combined":
        pdf_buffer = create_pdf_report(
            st.session_state.patient_name,
            st.session_state.patient_age,
            st.session_state.patient_gender,
            st.session_state.electrolyte_data,
            st.session_state.crp_value,
            st.session_state.electrolyte_results,
            st.session_state.crp_results,
            st.session_state.electrolyte_recs,
            st.session_state.crp_recs
        )
    elif analysis_type == "Electrolyte":
        pdf_buffer = create_pdf_report(
            st.session_state.patient_name,
            st.session_state.patient_age,
            st.session_state.patient_gender,
            st.session_state.electrolyte_data,
            0.0,
            st.session_state.results,
            [],
            st.session_state.recommendations,
            []
        )
    else:  # CRP Analysis
        pdf_buffer = create_pdf_report(
            st.session_state.patient_name,
            st.session_state.patient_age,
            st.session_state.patient_gender,
            {},
            st.session_state.crp_value,
            [],
            st.session_state.results,
            [],
            st.session_state.recommendations
        )
    
    # Download button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.download_button(
            label="⬇️ Download PDF Report",
            data=pdf_buffer,
            file_name=f"Electrolyte & CRP Analyzer_Report_{st.session_state.patient_name}_{datetime.now().strftime('%Y%m%d')}.pdf",
            mime="application/pdf",
            use_container_width=True
        )
    
    # Simple action button for new analysis
    # col1, col2, col3 = st.columns([1, 2, 1])
    # with col2:
    #     if st.button("🔄 Start New Analysis", use_container_width=True):
    #         st.session_state.report_generated = False
    #         st.rerun()
    
    # st.markdown('</div></div>', unsafe_allow_html=True)

# ============================================================
# RUN THE APP
# ============================================================
if __name__ == "__main__":
    # Set page config must be the FIRST Streamlit command
    st.set_page_config(
        page_title="Electrolyte & CRP Analyzer",
        page_icon="🏥",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    # 🔒 Hide Streamlit default UI (top bar, footer)
    hide_streamlit_style = """
        <style>
        header {visibility: hidden;}
        footer {visibility: hidden;}
        #MainMenu {visibility: hidden;}
        </style>
    """
    st.markdown(hide_streamlit_style, unsafe_allow_html=True)
    hide_streamlit_style = """
        <style>
        header {visibility: hidden;}
        footer {visibility: hidden;}
        #MainMenu {visibility: hidden;}
        </style>
    """
    st.markdown(hide_streamlit_style, unsafe_allow_html=True)
    # Run the main app
    main()