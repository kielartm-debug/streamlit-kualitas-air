import streamlit as st
import pandas as pd
from datetime import datetime
import io
from html import escape

# Konfigurasi halaman Streamlit
st.set_page_config(
    page_title="Analisis Kualitas Air",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    body {
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        background: linear-gradient(135deg, #f5f7ff 0%, #ffffff 100%);
        color: #1a1a1a;
    }
    
    .stApp {
        background: linear-gradient(135deg, #f5f7ff 0%, #ffffff 100%);
    }
    
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        box-shadow: 2px 0 10px rgba(102, 126, 234, 0.08);
    }
    
    [data-testid="stSidebar"] [data-testid="stBaseButton-primary"] {
        background-color: #667eea;
        color: white;
    }
    
    .stMetric {
        background: white;
        padding: 16px;
        border-radius: 8px;
        border: 1px solid #e8e8f0;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
    }
    
    .stNumberInput > div {
        background-color: #f8f9fa;
    }
    
    .stTextInput > div {
        background-color: #f8f9fa;
    }
    
    .stNumberInput input,
    .stTextInput input {
        color: #1a1a1a !important;
        font-weight: 500;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        font-weight: 700;
        height: 44px;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        box-shadow: 0 6px 16px rgba(102, 126, 234, 0.5);
        transform: translateY(-2px);
    }
    
    .header-section {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 60px 30px;
        text-align: center;
        color: white;
        border-radius: 12px;
        margin: -1rem -1rem 40px -1rem;
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.25);
    }
    
    .header-section h1 {
        font-size: 2.5em;
        font-weight: 800;
        margin-bottom: 10px;
        letter-spacing: -0.5px;
    }
    
    .header-section p {
        font-size: 1em;
        opacity: 0.95;
        font-weight: 500;
        letter-spacing: 0.3px;
    }
    
    .description-box {
        background: white;
        padding: 24px;
        border-radius: 8px;
        margin-bottom: 40px;
        border: 1px solid #e8e8f0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    }
    
    .description-box p {
        color: #333;
        line-height: 1.7;
        font-size: 14px;
        font-weight: 500;
    }
    
    .description-box strong {
        color: #667eea;
        font-weight: 700;
    }
    
    .section-title {
        font-size: 1.35em;
        font-weight: 800;
        color: #1a1a1a;
        margin: 45px 0 25px 0;
        padding-bottom: 14px;
        border-bottom: 3px solid;
        border-image: linear-gradient(135deg, #667eea, #764ba2) 1;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #fafbff 0%, #ffffff 100%);
        padding: 20px;
        border-radius: 8px;
        border: 1px solid #e8e8f0;
        text-align: center;
        transition: all 0.3s ease;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
    }
    
    .metric-card:hover {
        box-shadow: 0 6px 16px rgba(102, 126, 234, 0.15);
        border-color: #667eea;
        transform: translateY(-2px);
    }
    
    .metric-label {
        color: #666;
        font-size: 12px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 8px;
        font-weight: 700;
    }
    
    .metric-value {
        color: #1a1a1a;
        font-size: 28px;
        font-weight: 800;
    }
    
    .classification-card {
        background: linear-gradient(135deg, #fafbff 0%, #ffffff 100%);
        padding: 24px;
        border-radius: 8px;
        border: 2px solid #e8e8f0;
        transition: all 0.3s ease;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
    }
    
    .classification-card:hover {
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.2);
        border-color: #667eea;
        transform: translateY(-4px);
    }
    
    .classification-title {
        font-size: 1.05em;
        font-weight: 800;
        color: #1a1a1a;
        margin-bottom: 12px;
    }
    
    .classification-value {
        font-size: 2.2em;
        font-weight: 800;
        margin: 14px 0;
    }
    
    .status-good { 
        color: #16a34a; 
        background: linear-gradient(135deg, #dcfce7 0%, #f0fdf4 100%);
        padding: 12px;
        border-radius: 6px;
        margin: 10px -24px 0 -24px;
        padding: 14px 24px;
    }
    .status-medium { 
        color: #d97706; 
        background: linear-gradient(135deg, #fef3c7 0%, #fffbeb 100%);
        padding: 14px 24px;
        margin: 10px -24px 0 -24px;
        border-radius: 6px;
    }
    .status-bad { 
        color: #dc2626; 
        background: linear-gradient(135deg, #fee2e2 0%, #fef2f2 100%);
        padding: 14px 24px;
        margin: 10px -24px 0 -24px;
        border-radius: 6px;
    }
    
    .conclusion-box {
        padding: 32px;
        border-radius: 10px;
        margin: 25px 0;
        font-size: 1.1em;
        font-weight: 700;
        text-align: center;
        border-left: 5px solid;
        line-height: 1.8;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
    }
    
    .conclusion-good {
        background: linear-gradient(135deg, #dcfce7 0%, #f0fdf4 100%);
        border-left-color: #16a34a;
        color: #166534;
    }
    
    .conclusion-medium {
        background: linear-gradient(135deg, #fef3c7 0%, #fffbeb 100%);
        border-left-color: #d97706;
        color: #92400e;
    }
    
    .conclusion-bad {
        background: linear-gradient(135deg, #fee2e2 0%, #fef2f2 100%);
        border-left-color: #dc2626;
        color: #7f1d1d;
    }
    
    .guideline-box {
        background: white;
        padding: 22px;
        border-radius: 8px;
        border: 1px solid #e8e8f0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
        transition: all 0.3s ease;
    }
    
    .guideline-box:hover {
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.12);
        border-color: #667eea;
    }
    
    .guideline-box h4 {
        color: #1a1a1a;
        margin-bottom: 14px;
        font-size: 0.95em;
        font-weight: 800;
        color: #667eea;
    }
    
    .guideline-table {
        width: 100%;
        font-size: 13px;
        color: #1a1a1a;
    }
    
    .guideline-table tr {
        border-bottom: 1px solid #f0f0f0;
    }
    
    .guideline-table tr:last-child {
        border-bottom: none;
    }
    
    .guideline-table td {
        padding: 11px 0;
        color: #333;
        font-weight: 500;
    }
    
    .guideline-table td:first-child {
        font-weight: 800;
        color: #667eea;
        width: 40%;
    }
    
    .footer-section {
        text-align: center;
        color: #888;
        font-size: 12px;
        margin-top: 60px;
        padding-top: 25px;
        border-top: 2px solid #e8e8f0;
    }
    
    .footer-section p {
        margin: 5px 0;
        color: #666;
        font-weight: 500;
    }
    
    .sidebar-title {
        font-size: 1.15em;
        font-weight: 800;
        color: #1a1a1a;
        margin-bottom: 22px;
        margin-top: 15px;
        padding-bottom: 12px;
        border-bottom: 2px solid #667eea;
    }
    
    .info-message {
        background: linear-gradient(135deg, #e0e7ff 0%, #f0f4ff 100%);
        border: 2px solid #c7d2fe;
        border-radius: 8px;
        padding: 18px;
        color: #1e40af;
        font-size: 14px;
        font-weight: 600;
        box-shadow: 0 2px 8px rgba(102, 126, 234, 0.12);
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <style>
    :root {
        --bg: #f5f8fa;
        --surface: #ffffff;
        --text: #102a43;
        --muted: #627d98;
        --line: #d9e8ee;
        --primary: #0f766e;
        --primary-dark: #115e59;
        --accent: #1d4ed8;
        --good: #0f9f6e;
        --good-bg: #ddf7ec;
        --medium: #b7791f;
        --medium-bg: #fff4d6;
        --bad: #d64545;
        --bad-bg: #ffe4e6;
        --shadow: 0 14px 36px rgba(15, 45, 61, 0.08);
        --shadow-sm: 0 8px 22px rgba(15, 45, 61, 0.07);
        --ring: rgba(15, 118, 110, 0.16);
    }

    body,
    .stApp {
        background: linear-gradient(180deg, #fbfdfe 0%, var(--bg) 100%) !important;
        color: var(--text);
    }

    .main .block-container {
        max-width: 1160px;
        padding-top: 1.25rem;
        padding-bottom: 2.5rem;
    }

    [data-testid="stSidebar"] {
        background: #ffffff !important;
        border-right: 1px solid var(--line);
        box-shadow: none;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 2rem;
    }

    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p {
        color: var(--text);
        font-weight: 650;
    }

    [data-testid="stSidebar"] [data-testid="stBaseButton-primary"],
    .stButton > button {
        background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%) !important;
        color: white !important;
        border: none !important;
        min-height: 46px;
        border-radius: 8px;
        box-shadow: 0 12px 24px rgba(15, 118, 110, 0.18);
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        box-shadow: 0 14px 26px rgba(15, 118, 110, 0.28);
        transform: translateY(-1px);
    }

    .stButton > button *,
    [data-testid="stSidebar"] [data-testid="stBaseButton-primary"] * {
        color: #ffffff !important;
    }

    .stDownloadButton > button {
        background: var(--surface);
        color: var(--primary-dark);
        border: 1px solid rgba(15, 118, 110, 0.28);
        font-weight: 750;
        min-height: 46px;
        border-radius: 8px;
        box-shadow: var(--shadow-sm);
    }

    .stDownloadButton > button:hover {
        background: #ecfdf5;
        border-color: var(--primary);
        color: var(--primary-dark);
    }

    .stMetric,
    .description-box,
    .guideline-box,
    .classification-card {
        background: var(--surface) !important;
        border: 1px solid var(--line) !important;
        border-radius: 8px !important;
        box-shadow: 0 10px 26px rgba(15, 45, 61, 0.05) !important;
    }

    [data-testid="stMetricLabel"] {
        color: var(--muted);
        font-weight: 750;
    }

    [data-testid="stMetricValue"] {
        color: var(--text);
        font-weight: 850;
    }

    .header-section {
        background:
            linear-gradient(135deg, rgba(15, 118, 110, 0.98) 0%, rgba(31, 111, 185, 0.96) 100%) !important;
        padding: 46px 38px;
        text-align: left;
        border-radius: 12px;
        margin: 0 0 18px 0;
        box-shadow: 0 18px 44px rgba(15, 76, 92, 0.16);
        overflow: hidden;
        position: relative;
    }

    .header-section::before {
        content: "";
        position: absolute;
        inset: 0;
        background:
            linear-gradient(90deg, rgba(255, 255, 255, 0.10) 1px, transparent 1px),
            linear-gradient(180deg, rgba(255, 255, 255, 0.08) 1px, transparent 1px);
        background-size: 42px 42px;
        opacity: 0.28;
    }

    .header-section h1 {
        font-size: 2.55rem;
        line-height: 1.12;
        letter-spacing: 0;
        max-width: 780px;
        position: relative;
        z-index: 1;
    }

    .header-section p {
        max-width: 680px;
        letter-spacing: 0;
        position: relative;
        z-index: 1;
    }

    .hero-kicker {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 7px 11px;
        margin-bottom: 18px;
        border-radius: 999px;
        background: rgba(255, 255, 255, 0.16);
        color: rgba(255, 255, 255, 0.94);
        font-size: 0.8rem;
        font-weight: 750;
        position: relative;
        z-index: 1;
    }

    .hero-kicker::before {
        content: "";
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #9af2df;
        box-shadow: 0 0 0 4px rgba(154, 242, 223, 0.18);
    }

    .description-box {
        display: grid;
        grid-template-columns: 1fr auto;
        gap: 20px;
        align-items: center;
        margin-bottom: 32px;
        padding: 22px 24px;
    }

    .description-box p {
        color: var(--muted);
        font-size: 0.95rem;
        font-weight: 550;
    }

    .description-pill {
        display: inline-flex;
        align-items: center;
        min-height: 34px;
        padding: 0 13px;
        border-radius: 999px;
        background: #e6f7f5;
        color: var(--primary-dark);
        font-size: 0.78rem;
        font-weight: 800;
        white-space: nowrap;
    }

    .description-box strong,
    .guideline-box h4,
    .guideline-table td:first-child {
        color: var(--primary-dark) !important;
    }

    .section-title {
        color: var(--text);
        font-size: 1.12rem;
        margin: 40px 0 18px 0;
        padding-bottom: 12px;
        border-bottom: 1px solid var(--line);
        border-image: none;
        position: relative;
        display: flex;
        align-items: center;
        gap: 11px;
        line-height: 1.2;
    }

    .section-title::after {
        content: "";
        position: absolute;
        left: 0;
        bottom: -1px;
        width: 72px;
        height: 3px;
        background: linear-gradient(90deg, var(--primary), var(--accent));
        border-radius: 999px;
    }

    .section-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 32px;
        height: 32px;
        border-radius: 8px;
        background: #e6f7f5;
        color: var(--primary-dark);
        font-size: 1rem;
        flex: 0 0 auto;
    }

    .classification-card {
        min-height: 188px;
        transition: all 0.2s ease;
        padding: 22px !important;
    }

    .classification-card:hover,
    .guideline-box:hover {
        box-shadow: var(--shadow) !important;
        border-color: rgba(15, 118, 110, 0.35) !important;
        transform: translateY(-2px);
    }

    .classification-title {
        color: var(--text);
        font-size: 0.95rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        margin-bottom: 18px;
    }

    .classification-name {
        display: inline-flex;
        align-items: center;
        gap: 10px;
        min-width: 0;
    }

    .card-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 34px;
        height: 34px;
        border-radius: 8px;
        background: #eff8f9;
        color: var(--primary-dark);
        font-size: 1.05rem;
        flex: 0 0 auto;
    }

    .param-tag {
        display: inline-flex;
        align-items: center;
        min-height: 25px;
        padding: 0 9px;
        border-radius: 999px;
        background: #eff8f9;
        color: var(--primary-dark);
        font-size: 0.7rem;
        font-weight: 800;
    }

    .classification-value {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        min-width: 116px;
        font-size: 1.55rem;
        margin: 0 0 12px 0;
        border-radius: 999px;
    }

    .status-good {
        color: #087f5b;
        background: var(--good-bg);
        padding: 10px 18px;
    }

    .status-medium {
        color: var(--medium);
        background: var(--medium-bg);
        padding: 10px 18px;
    }

    .status-bad {
        color: var(--bad);
        background: var(--bad-bg);
        padding: 10px 18px;
    }

    .conclusion-box {
        padding: 28px 30px;
        text-align: left;
        border: 1px solid;
        border-left-width: 5px;
        box-shadow: var(--shadow-sm);
    }

    .conclusion-good {
        background: var(--good-bg);
        border-color: rgba(15, 159, 110, 0.26);
        border-left-color: var(--good);
        color: #075f46;
    }

    .conclusion-medium {
        background: var(--medium-bg);
        border-color: rgba(183, 121, 31, 0.26);
        border-left-color: var(--medium);
        color: #7a4b12;
    }

    .conclusion-bad {
        background: var(--bad-bg);
        border-color: rgba(214, 69, 69, 0.26);
        border-left-color: var(--bad);
        color: #8f1f2d;
    }

    .guideline-box {
        min-height: 194px;
        transition: all 0.2s ease;
        padding: 22px !important;
    }

    .guideline-box h4 {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 18px;
        line-height: 1.3;
    }

    .guideline-table {
        border-collapse: collapse;
    }

    .guideline-table tr {
        border-bottom: 1px solid #edf3f5;
    }

    .guideline-table td {
        color: var(--muted);
        font-weight: 550;
    }

    .sidebar-title {
        color: var(--text);
        border-bottom-color: var(--primary);
        display: flex;
        align-items: center;
        gap: 10px;
        line-height: 1.25;
    }

    .sidebar-title-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 30px;
        height: 30px;
        border-radius: 8px;
        background: #e6f7f5;
        color: var(--primary-dark);
        font-size: 0.95rem;
    }

    .sidebar-helper {
        background: #f4fafb;
        border: 1px solid var(--line);
        border-radius: 8px;
        padding: 14px 15px;
        color: var(--muted);
        font-size: 0.82rem;
        line-height: 1.55;
        font-weight: 600;
    }

    .sidebar-helper strong {
        color: var(--primary-dark);
    }

    .info-message {
        display: flex;
        align-items: center;
        gap: 12px;
        background: #e6f7f5;
        border: 1px solid rgba(15, 118, 110, 0.2);
        color: var(--primary-dark);
        box-shadow: var(--shadow-sm);
    }

    .caption-text {
        color: var(--muted);
        font-size: 12px;
        margin-top: 12px;
        font-weight: 650;
    }

    .stat-card {
        background: var(--surface);
        border: 1px solid var(--line);
        border-radius: 8px;
        min-height: 148px;
        padding: 20px 22px 22px 22px;
        box-shadow: 0 10px 26px rgba(15, 45, 61, 0.05);
        position: relative;
        overflow: hidden;
    }

    .stat-card::before {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, var(--primary), var(--accent));
    }

    .stat-label {
        color: var(--muted);
        font-size: 0.78rem;
        font-weight: 800;
        letter-spacing: 0;
        margin-bottom: 14px;
        display: flex;
        align-items: center;
        gap: 10px;
    }

    .stat-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 32px;
        height: 32px;
        border-radius: 8px;
        background: #eff8f9;
        color: var(--primary-dark);
        font-size: 1rem;
        flex: 0 0 auto;
    }

    .stat-value {
        color: var(--text);
        font-size: clamp(1.55rem, 2.6vw, 2.05rem);
        line-height: 1.14;
        font-weight: 850;
        word-break: break-word;
    }

    .stat-note {
        color: var(--muted);
        font-size: 0.78rem;
        font-weight: 600;
        margin-top: 12px;
        line-height: 1.45;
    }

    .status-dot {
        display: none;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid var(--line);
        border-radius: 8px;
        box-shadow: var(--shadow-sm);
        overflow: hidden;
        margin-top: 6px;
        margin-bottom: 10px;
    }

    [data-testid="stDataFrame"] div {
        font-size: 0.92rem;
    }

    [data-testid="stHorizontalBlock"] {
        gap: 1rem;
    }

    .summary-table-wrap {
        background: var(--surface);
        border: 1px solid var(--line);
        border-radius: 8px;
        box-shadow: var(--shadow-sm);
        overflow: hidden;
        margin-top: 6px;
    }

    .summary-table {
        width: 100%;
        min-width: 980px;
        border-collapse: collapse;
        color: var(--text);
        font-size: 0.92rem;
    }

    .summary-table th {
        background: #f3f8fa;
        color: var(--primary-dark);
        text-align: left;
        padding: 15px 18px;
        font-weight: 850;
        border-bottom: 1px solid var(--line);
    }

    .summary-table td {
        padding: 16px 18px;
        border-bottom: 1px solid #edf3f5;
        color: var(--muted);
        font-weight: 650;
        vertical-align: middle;
    }

    .summary-table tr:last-child td {
        border-bottom: none;
    }

    .summary-table td:first-child {
        color: var(--text);
        font-weight: 850;
    }

    .table-badge {
        display: inline-flex;
        align-items: center;
        min-height: 28px;
        padding: 0 11px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 850;
    }

    .badge-good {
        background: var(--good-bg);
        color: #087f5b;
    }

    .badge-medium {
        background: var(--medium-bg);
        color: var(--medium);
    }

    .badge-bad {
        background: var(--bad-bg);
        color: var(--bad);
    }

    /* Streamlit/BaseWeb input fields */
    [data-testid="stTextInput"] > div,
    [data-testid="stNumberInput"] > div {
        background: transparent !important;
    }

    [data-testid="stTextInput"] div[data-baseweb="input"],
    [data-testid="stNumberInput"] div[data-baseweb="input"],
    [data-testid="stTextInput"] div[data-baseweb="base-input"],
    [data-testid="stNumberInput"] div[data-baseweb="base-input"] {
        background-color: #ffffff !important;
        border: 1px solid #cfe0e7 !important;
        border-radius: 8px !important;
        box-shadow: none !important;
    }

    [data-testid="stTextInput"] div[data-baseweb="input"]:focus-within,
    [data-testid="stNumberInput"] div[data-baseweb="input"]:focus-within,
    [data-testid="stTextInput"] div[data-baseweb="base-input"]:focus-within,
    [data-testid="stNumberInput"] div[data-baseweb="base-input"]:focus-within {
        border-color: var(--primary) !important;
        box-shadow: 0 0 0 3px var(--ring) !important;
    }

    [data-testid="stTextInput"] div[data-baseweb="input"] > div,
    [data-testid="stNumberInput"] div[data-baseweb="input"] > div,
    [data-testid="stTextInput"] div[data-baseweb="base-input"] > div,
    [data-testid="stNumberInput"] div[data-baseweb="base-input"] > div {
        background-color: #ffffff !important;
        border-radius: 8px !important;
    }

    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input {
        background-color: #ffffff !important;
        color: var(--text) !important;
        caret-color: var(--primary) !important;
        font-weight: 650 !important;
        border-radius: 8px !important;
    }

    [data-testid="stTextInput"] input::placeholder {
        color: #8aa2b2 !important;
        opacity: 1 !important;
    }

    [data-testid="stNumberInput"] button {
        background-color: #f3f8fa !important;
        color: var(--primary-dark) !important;
        border-left: 1px solid #d9e8ee !important;
        box-shadow: none !important;
    }

    [data-testid="stNumberInput"] button *,
    [data-testid="stNumberInput"] button span {
        color: var(--primary-dark) !important;
    }

    [data-testid="stNumberInput"] button:hover {
        background-color: #e6f7f5 !important;
        color: var(--primary-dark) !important;
    }

    [data-testid="stNumberInput"] svg,
    [data-testid="stNumberInput"] button svg {
        fill: var(--primary-dark) !important;
        color: var(--primary-dark) !important;
    }

    header[data-testid="stHeader"] {
        background: #ffffff !important;
        border-bottom: 1px solid var(--line);
    }

    [data-testid="stToolbar"] {
        color: var(--muted) !important;
    }

    .footer-section {
        border-top: 1px solid var(--line);
    }

    .footer-section p {
        color: var(--muted);
    }

    @media (max-width: 768px) {
        .main .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .header-section {
            padding: 38px 24px;
        }

        .header-section h1 {
            font-size: 2rem;
        }

        .description-box,
        .classification-card,
        .guideline-box {
            padding: 18px;
        }

        .description-box {
            grid-template-columns: 1fr;
        }
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <style>
    :root {
        --navy: #061b45;
        --navy-2: #082a63;
        --blue: #0f66c2;
        --cyan: #22b6f2;
        --teal: #2fcf91;
        --ink: #092653;
        --soft-blue: #eef8ff;
        --soft-orange: #fff6eb;
        --soft-purple: #f6f1ff;
        --soft-green: #eefbf4;
        --border-blue: #bfe4ff;
        --border-orange: #f8d9b1;
        --border-purple: #d9caf9;
        --border-green: #bcebd4;
        --page-line: #d8e8f5;
    }

    body,
    .stApp {
        background: #f7fbff !important;
        color: var(--ink);
    }

    .main .block-container {
        max-width: 1260px;
        padding: 0 1.7rem 2.5rem 1.7rem;
    }

    [data-testid="stSidebar"] {
        background:
            radial-gradient(circle at 50% 95%, rgba(22, 167, 230, 0.32), transparent 18%),
            linear-gradient(180deg, #061942 0%, #08265c 62%, #063a77 100%) !important;
        border-right: none;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding: 2rem 1.25rem;
    }

    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p {
        color: #ffffff !important;
    }

    .sidebar-brand {
        display: flex;
        align-items: center;
        gap: 13px;
        margin: 0 0 26px 0;
        color: #ffffff;
    }

    .brand-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 48px;
        height: 48px;
        border-radius: 14px;
        background: linear-gradient(135deg, #e8fbff, #18a8f6 54%, #0b58b7);
        box-shadow: 0 12px 28px rgba(21, 166, 235, 0.28);
        font-size: 1.65rem;
    }

    .brand-title {
        font-size: 1.05rem;
        font-weight: 850;
        line-height: 1.15;
    }

    .brand-subtitle {
        color: #69d6ff;
        font-size: 1.15rem;
        font-weight: 700;
        margin-top: 4px;
    }

    .sidebar-nav {
        display: flex;
        align-items: center;
        gap: 10px;
        min-height: 52px;
        padding: 0 16px;
        margin-bottom: 26px;
        border-radius: 8px;
        background: linear-gradient(135deg, #1da7ff 0%, #45d6a0 100%);
        color: #ffffff;
        font-weight: 850;
        box-shadow: 0 14px 28px rgba(22, 159, 230, 0.22);
    }

    .sidebar-title {
        color: #ffffff !important;
        border-bottom: 1px solid rgba(124, 205, 255, 0.42);
        margin: 22px 0 18px 0;
        padding-bottom: 10px;
        text-transform: uppercase;
        font-size: 0.82rem;
        letter-spacing: 0.04em;
    }

    .sidebar-title-icon,
    .sidebar-helper,
    .sidebar-helper strong {
        color: #ffffff !important;
    }

    .sidebar-title-icon {
        background: rgba(255, 255, 255, 0.12);
    }

    .sidebar-helper {
        background: rgba(255, 255, 255, 0.08);
        border: 1px solid rgba(124, 205, 255, 0.22);
        line-height: 1.6;
    }

    .sidebar-about {
        margin-top: 34px;
        padding-top: 20px;
        border-top: 1px solid rgba(124, 205, 255, 0.34);
        color: #eaf7ff;
        font-size: 0.84rem;
        line-height: 1.7;
        font-weight: 550;
    }

    .sidebar-about-title {
        color: #ffffff;
        font-weight: 850;
        text-transform: uppercase;
        font-size: 0.82rem;
        margin-bottom: 12px;
    }

    [data-testid="stTextInput"] div[data-baseweb="input"],
    [data-testid="stNumberInput"] div[data-baseweb="input"],
    [data-testid="stTextInput"] div[data-baseweb="base-input"],
    [data-testid="stNumberInput"] div[data-baseweb="base-input"] {
        background-color: #ffffff !important;
        border: 1px solid rgba(255, 255, 255, 0.65) !important;
        border-radius: 8px !important;
    }

    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input {
        background-color: #ffffff !important;
        color: var(--ink) !important;
        min-height: 44px;
    }

    [data-testid="stNumberInput"] button {
        background: #f3f8ff !important;
        color: var(--ink) !important;
    }

    .stButton > button {
        background: linear-gradient(135deg, #1da7ff 0%, #45d6a0 100%) !important;
        min-height: 56px;
        border-radius: 8px;
        font-size: 1rem;
        font-weight: 850;
        box-shadow: 0 14px 30px rgba(31, 174, 199, 0.24);
    }

    header[data-testid="stHeader"] {
        background: transparent !important;
        border-bottom: none;
    }

    .header-section {
        display: grid;
        grid-template-columns: 96px minmax(0, 1fr);
        gap: 24px;
        align-items: center;
        background:
            radial-gradient(circle at 90% 52%, rgba(33, 160, 228, 0.18), transparent 18%),
            linear-gradient(90deg, #f8fcff 0%, #ffffff 58%, #eaf7ff 100%) !important;
        min-height: 206px;
        padding: 34px 42px;
        border-radius: 0;
        margin: 0 -1.7rem 22px -1.7rem;
        box-shadow: 0 1px 0 var(--page-line);
        color: var(--ink);
        overflow: hidden;
    }

    .header-section::before {
        content: "";
        position: absolute;
        right: -40px;
        bottom: -18px;
        width: 360px;
        height: 112px;
        background:
            radial-gradient(ellipse at center, rgba(32, 154, 224, 0.22), transparent 66%);
        opacity: 0.95;
    }

    .hero-icon {
        display: flex;
        align-items: center;
        justify-content: center;
        width: 90px;
        height: 90px;
        border-radius: 50%;
        background: #effaff;
        border: 1px solid #cfeaff;
        box-shadow: 0 14px 28px rgba(7, 57, 112, 0.12);
        font-size: 3rem;
        position: relative;
        z-index: 1;
    }

    .hero-kicker {
        display: none;
    }

    .header-section h1 {
        color: var(--ink);
        font-size: clamp(2rem, 3.2vw, 2.8rem);
        margin: 0 0 8px 0;
        font-weight: 900;
        line-height: 1.06;
        max-width: 900px;
    }

    .header-section h2 {
        color: #0c2a5c;
        font-size: clamp(1.25rem, 2.3vw, 1.85rem);
        margin: 0 0 12px 0;
        font-weight: 850;
        line-height: 1.18;
        position: relative;
        z-index: 1;
    }

    .header-section p {
        color: #3d5578;
        max-width: 760px;
        line-height: 1.6;
        font-weight: 550;
    }

    .description-box {
        display: none;
    }

    .section-title {
        margin: 28px 0 18px 0;
        padding: 0;
        border-bottom: none;
        color: #0d4287;
        font-size: 1.2rem;
        text-transform: uppercase;
        letter-spacing: 0;
    }

    .section-title::after {
        display: none;
    }

    .section-icon {
        background: transparent;
        color: #0f8bd8;
        width: 30px;
        height: 30px;
        font-size: 1.25rem;
    }

    .analysis-grid {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 18px;
    }

    .analysis-card,
    .conclusion-analysis-card,
    .criteria-card {
        border-radius: 8px;
        border: 1px solid;
        padding: 22px;
        min-height: 186px;
        box-shadow: 0 14px 32px rgba(11, 54, 100, 0.06);
    }

    .card-blue {
        background: linear-gradient(135deg, #f1faff 0%, #ffffff 100%);
        border-color: var(--border-blue);
    }

    .card-orange {
        background: linear-gradient(135deg, #fff8ef 0%, #ffffff 100%);
        border-color: var(--border-orange);
    }

    .card-purple {
        background: linear-gradient(135deg, #f8f3ff 0%, #ffffff 100%);
        border-color: var(--border-purple);
    }

    .card-green {
        background: linear-gradient(135deg, #effbf4 0%, #ffffff 100%);
        border-color: var(--border-green);
    }

    .analysis-title {
        font-size: 0.92rem;
        font-weight: 850;
        text-align: center;
        margin-bottom: 22px;
    }

    .analysis-body {
        display: grid;
        grid-template-columns: 74px 1fr;
        gap: 18px;
        align-items: center;
    }

    .analysis-icon {
        display: flex;
        align-items: center;
        justify-content: center;
        width: 68px;
        height: 68px;
        border-radius: 50%;
        font-size: 2rem;
        box-shadow: 0 10px 20px rgba(7, 57, 112, 0.10);
    }

    .icon-blue { background: #dff2ff; color: #0878ce; }
    .icon-orange { background: #fff0d9; color: #e87813; }
    .icon-purple { background: #efe5ff; color: #7e4bd8; }
    .icon-green { background: #d9f7e7; color: #18a764; }

    .analysis-value {
        color: var(--ink);
        font-size: 2rem;
        font-weight: 900;
        line-height: 1;
    }

    .analysis-unit {
        font-size: 0.9rem;
        font-weight: 800;
        margin-left: 4px;
    }

    .analysis-badge {
        display: inline-flex;
        justify-content: center;
        min-width: 98px;
        margin-top: 16px;
        padding: 9px 18px;
        border-radius: 999px;
        background: linear-gradient(135deg, #43c97b, #29b76f);
        color: #ffffff;
        font-size: 0.86rem;
        font-weight: 900;
    }

    .analysis-badge.badge-good {
        background: linear-gradient(135deg, #43c97b, #29b76f);
        color: #ffffff;
        border: none;
    }

    .analysis-badge.badge-medium {
        background: linear-gradient(135deg, #f6b84b, #e9911a);
        color: #ffffff;
        border: none;
    }

    .analysis-badge.badge-bad {
        background: linear-gradient(135deg, #ef6b72, #d63d4b);
        color: #ffffff;
        border: none;
    }

    .analysis-rule {
        margin-top: 18px;
        text-align: center;
        color: var(--ink);
        font-size: 0.9rem;
        font-weight: 650;
    }

    .conclusion-analysis-card {
        display: grid;
        grid-template-columns: 74px 1fr;
        gap: 18px;
        align-items: center;
    }

    .conclusion-analysis-card h3 {
        color: #0d655f;
        font-size: 1.35rem;
        line-height: 1.25;
        margin-bottom: 16px;
    }

    .conclusion-analysis-card p {
        color: #173b66;
        font-size: 0.9rem;
        line-height: 1.55;
        font-weight: 550;
    }

    .summary-table-wrap {
        border-radius: 8px;
        box-shadow: 0 12px 30px rgba(12, 65, 126, 0.07);
        overflow-x: auto;
    }

    .summary-table th {
        background: linear-gradient(180deg, #1762b6, #0d4b93);
        color: #ffffff;
        padding: 15px 16px;
        text-align: center;
    }

    .summary-table td {
        color: var(--ink);
        padding: 17px 16px;
        text-align: center;
        background: #ffffff;
    }

    .summary-table td:first-child,
    .summary-table th:first-child {
        text-align: left;
    }

    .table-badge {
        min-width: 74px;
        justify-content: center;
        border: 1px solid;
    }

    .badge-good {
        background: #e5f9ec;
        color: #0b7b45;
        border-color: #65d394;
    }

    .badge-medium {
        background: #fff4d6;
        color: #a35b08;
        border-color: #e9b25b;
    }

    .badge-bad {
        background: #ffe4e6;
        color: #b32736;
        border-color: #ef8490;
    }

    .criteria-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 18px;
    }

    .criteria-card {
        min-height: 132px;
        display: grid;
        grid-template-columns: 70px 1fr;
        gap: 18px;
        align-items: center;
    }

    .criteria-card h4 {
        margin: 0 0 8px 0;
        font-size: 0.96rem;
        font-weight: 900;
        text-align: left;
    }

    .criteria-card ul {
        margin: 0;
        padding-left: 18px;
        color: var(--ink);
        font-size: 0.9rem;
        line-height: 1.7;
        font-weight: 600;
    }

    .download-panel {
        display: grid;
        grid-template-columns: 70px 1fr minmax(220px, 260px);
        gap: 18px;
        align-items: center;
        margin-top: 28px;
        padding: 22px 26px;
        border-radius: 8px;
        background: linear-gradient(135deg, #e8fbf4, #f7fffc);
        border: 1px solid var(--border-green);
    }

    .download-panel h3 {
        color: var(--ink);
        font-size: 1rem;
        margin: 0 0 6px 0;
    }

    .download-panel p {
        color: #27466f;
        margin: 0;
        font-size: 0.9rem;
        font-weight: 550;
    }

    .stDownloadButton > button {
        background: linear-gradient(135deg, #29b76f, #20a968) !important;
        color: #ffffff !important;
        border: none !important;
        min-height: 50px;
        box-shadow: 0 12px 24px rgba(32, 169, 104, 0.22);
    }

    .stDownloadButton > button * {
        color: #ffffff !important;
    }

    .info-message {
        background: #eef8ff;
        border-color: var(--border-blue);
        color: var(--ink);
    }

    .footer-section {
        margin-top: 36px;
    }

    @media (max-width: 1100px) {
        .analysis-grid {
            grid-template-columns: repeat(2, minmax(0, 1fr));
        }

        .criteria-grid {
            grid-template-columns: 1fr;
        }
    }

    @media (max-width: 768px) {
        .main .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .header-section {
            grid-template-columns: 1fr;
            margin-left: -1rem;
            margin-right: -1rem;
            padding: 30px 22px;
        }

        .analysis-grid,
        .criteria-grid,
        .download-panel {
            grid-template-columns: 1fr;
        }

        .analysis-body,
        .conclusion-analysis-card,
        .criteria-card {
            grid-template-columns: 1fr;
            text-align: center;
        }

        .analysis-icon {
            margin: 0 auto;
        }

        .criteria-card h4 {
            text-align: center;
        }
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <style>
    div[data-testid="stHorizontalBlock"] {
        gap: 1.15rem !important;
        align-items: stretch;
    }

    div[data-testid="stHorizontalBlock"] > div {
        min-width: 0;
    }

    .analysis-card,
    .conclusion-analysis-card {
        min-height: 238px;
        height: 100%;
        padding: 24px 20px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }

    .analysis-title {
        min-height: 36px;
        margin-bottom: 16px;
        line-height: 1.25;
    }

    .analysis-body {
        grid-template-columns: 68px minmax(0, 1fr);
        gap: 16px;
        align-items: center;
    }

    .analysis-icon {
        width: 64px;
        height: 64px;
        font-size: 1.85rem;
    }

    .analysis-value {
        font-size: clamp(1.65rem, 2.2vw, 2rem);
        white-space: nowrap;
    }

    .analysis-badge {
        min-width: 92px;
        margin-top: 14px;
        padding: 8px 16px;
    }

    .analysis-rule {
        min-height: 42px;
        margin-top: 16px;
        line-height: 1.45;
    }

    .conclusion-analysis-card {
        display: grid;
        grid-template-columns: 64px minmax(0, 1fr);
        align-content: center;
        justify-content: initial;
        gap: 16px;
    }

    .conclusion-analysis-card h3 {
        font-size: 1.18rem;
        margin-bottom: 12px;
        line-height: 1.32;
    }

    .conclusion-analysis-card p {
        margin: 0;
    }

    .summary-table-wrap {
        margin-top: 4px;
        margin-bottom: 10px;
    }

    .summary-table th,
    .summary-table td {
        padding: 15px 14px;
        line-height: 1.4;
    }

    .criteria-grid {
        gap: 1.15rem;
    }

    .criteria-card {
        min-height: 150px;
        padding: 22px 24px;
    }

    .recommendation-panel {
        margin-top: 24px;
        padding: 24px 26px;
        border-radius: 8px;
        border: 1px solid #f0cf82;
        background: linear-gradient(135deg, #fff8e8 0%, #ffffff 100%);
        box-shadow: 0 12px 28px rgba(117, 82, 13, 0.07);
    }

    .recommendation-head {
        display: flex;
        align-items: center;
        gap: 12px;
        color: #8a5600;
        font-size: 1.05rem;
        font-weight: 900;
        margin-bottom: 16px;
    }

    .recommendation-list {
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 12px;
        margin: 0;
        padding: 0;
        list-style: none;
    }

    .recommendation-item {
        display: grid;
        grid-template-columns: 34px 1fr;
        gap: 12px;
        align-items: start;
        padding: 14px;
        border-radius: 8px;
        background: #ffffff;
        border: 1px solid #f4dfaa;
        color: #173b66;
        font-size: 0.9rem;
        line-height: 1.55;
        font-weight: 600;
    }

    .recommendation-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 32px;
        height: 32px;
        border-radius: 8px;
        background: #fff1cc;
        color: #a35b08;
        font-weight: 900;
    }

    @media (max-width: 1100px) {
        .analysis-card,
        .conclusion-analysis-card {
            min-height: 220px;
        }

        .recommendation-list {
            grid-template-columns: 1fr;
        }
    }

    @media (max-width: 768px) {
        div[data-testid="stHorizontalBlock"] {
            gap: 0.9rem !important;
        }

        .analysis-card,
        .conclusion-analysis-card {
            min-height: auto;
        }
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <style>
    [data-testid="stSidebar"] label {
        font-size: 0.92rem !important;
        line-height: 1.25 !important;
        margin-bottom: 7px !important;
        font-weight: 800 !important;
    }

    [data-testid="stSidebar"] [data-testid="stTextInput"],
    [data-testid="stSidebar"] [data-testid="stNumberInput"] {
        margin-bottom: 17px !important;
    }

    [data-testid="stSidebar"] div[data-baseweb="input"],
    [data-testid="stSidebar"] div[data-baseweb="base-input"] {
        min-height: 46px !important;
        max-height: 48px !important;
        overflow: hidden !important;
        border-radius: 8px !important;
    }

    [data-testid="stSidebar"] input {
        min-height: 46px !important;
        height: 46px !important;
        padding: 0 14px !important;
        font-size: 0.98rem !important;
        font-weight: 750 !important;
        line-height: 46px !important;
    }

    [data-testid="stSidebar"] [data-testid="stNumberInput"] button {
        width: 42px !important;
        min-width: 42px !important;
        height: 46px !important;
        padding: 0 !important;
        border-radius: 0 !important;
    }

    [data-testid="stSidebar"] [data-testid="stNumberInput"] button:last-child {
        border-top-right-radius: 8px !important;
        border-bottom-right-radius: 8px !important;
    }

    [data-testid="stSidebar"] .sidebar-helper {
        margin-bottom: 18px;
    }

    div[data-testid="stHorizontalBlock"] {
        gap: 1.45rem !important;
    }

    div[data-testid="column"] {
        min-width: 0 !important;
    }

    .analysis-card,
    .conclusion-analysis-card,
    .criteria-card,
    .summary-table-wrap,
    .recommendation-panel,
    .download-panel {
        margin-bottom: 4px;
    }

    .recommendation-panel {
        display: block !important;
        clear: both;
        margin: 28px 0 6px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Preset final agar bentuk mendekati referensi: sidebar, kartu, tabel, kriteria, dan download.
st.markdown("""
    <style>
    :root {
        --ref-navy: #061b45;
        --ref-blue: #0f4f9a;
        --ref-title: #092653;
        --ref-muted: #36527a;
    }

    .stApp {
        background: #ffffff !important;
    }

    [data-testid="stSidebar"] {
        width: 280px !important;
        min-width: 280px !important;
        max-width: 280px !important;
        background:
            radial-gradient(circle at 50% 96%, rgba(25, 155, 220, 0.42), transparent 21%),
            linear-gradient(180deg, #061633 0%, #071f50 52%, #064078 100%) !important;
    }

    [data-testid="stSidebar"] > div:first-child {
        width: 280px !important;
        padding: 28px 20px 24px 20px !important;
    }

    .main .block-container {
        max-width: 1320px;
        padding: 0 28px 34px 28px !important;
    }

    .sidebar-brand {
        margin-bottom: 25px;
    }

    .brand-icon {
        width: 46px;
        height: 46px;
        border-radius: 12px;
    }

    .brand-title {
        font-size: 1rem;
    }

    .brand-subtitle {
        font-size: 1.12rem;
        color: #7bd8ff;
    }

    .sidebar-nav {
        min-height: 52px;
        margin-bottom: 30px;
        padding: 0 16px;
        border-radius: 8px;
        font-size: 1rem;
    }

    .sidebar-title {
        margin: 0 0 18px 0 !important;
        padding-bottom: 10px;
        color: #ffffff !important;
        font-size: 0.83rem !important;
        letter-spacing: 0.035em;
    }

    .sidebar-title-icon {
        display: none !important;
    }

    .sidebar-helper {
        display: none !important;
    }

    [data-testid="stSidebar"] label {
        margin: 0 0 7px 0 !important;
        color: #ffffff !important;
        font-size: 0.86rem !important;
        font-weight: 800 !important;
    }

    [data-testid="stSidebar"] [data-testid="stTextInput"],
    [data-testid="stSidebar"] [data-testid="stNumberInput"] {
        margin-bottom: 17px !important;
    }

    [data-testid="stSidebar"] div[data-baseweb="input"],
    [data-testid="stSidebar"] div[data-baseweb="base-input"] {
        min-height: 44px !important;
        height: 44px !important;
        border-radius: 7px !important;
        border: 1px solid rgba(230, 244, 255, 0.9) !important;
        box-shadow: 0 8px 18px rgba(0, 0, 0, 0.10) !important;
    }

    [data-testid="stSidebar"] input {
        min-height: 44px !important;
        height: 44px !important;
        padding: 0 13px !important;
        font-size: 0.9rem !important;
        font-weight: 650 !important;
        color: #092653 !important;
    }

    [data-testid="stSidebar"] [data-testid="stNumberInput"] button {
        width: 36px !important;
        min-width: 36px !important;
        height: 44px !important;
        background: #f3f8ff !important;
        border-left: 1px solid #d8e8f5 !important;
    }

    .stButton > button {
        min-height: 56px !important;
        margin-top: 6px;
        border-radius: 8px !important;
        font-size: 1rem !important;
        font-weight: 850 !important;
    }

    .sidebar-about {
        margin-top: 36px;
        padding-top: 20px;
        font-size: 0.82rem;
        line-height: 1.68;
    }

    .header-section {
        min-height: 205px !important;
        margin: 0 -28px 22px -28px !important;
        padding: 34px 44px !important;
        grid-template-columns: 96px minmax(0, 1fr) !important;
        gap: 24px !important;
        background:
            linear-gradient(90deg, rgba(248, 252, 255, 0.98) 0%, rgba(255,255,255,0.98) 58%, rgba(232, 247, 255, 0.86) 100%),
            radial-gradient(circle at 92% 45%, rgba(28, 150, 220, 0.22), transparent 20%) !important;
    }

    .hero-icon {
        width: 90px !important;
        height: 90px !important;
        font-size: 3rem !important;
    }

    .header-section h1 {
        font-size: 2.65rem !important;
        letter-spacing: 0 !important;
        margin-bottom: 8px !important;
    }

    .header-section h2 {
        font-size: 1.75rem !important;
        margin-bottom: 12px !important;
    }

    .header-section p {
        font-size: 0.98rem !important;
        max-width: 780px !important;
    }

    .section-title {
        margin: 26px 0 16px 0 !important;
        color: #0d4287 !important;
        font-size: 1.15rem !important;
        font-weight: 900 !important;
        text-transform: uppercase;
    }

    .section-icon {
        width: 28px !important;
        height: 28px !important;
        font-size: 1.12rem !important;
    }

    div[data-testid="stHorizontalBlock"] {
        gap: 1rem !important;
    }

    div[data-testid="column"] {
        padding-left: 0 !important;
        padding-right: 0 !important;
    }

    .analysis-card,
    .conclusion-analysis-card {
        min-height: 190px !important;
        height: 190px !important;
        padding: 20px 20px !important;
        border-radius: 8px !important;
        box-shadow: none !important;
    }

    .analysis-title {
        min-height: 24px !important;
        margin-bottom: 20px !important;
        font-size: 0.88rem !important;
        line-height: 1.25 !important;
        text-align: center !important;
    }

    .analysis-body {
        grid-template-columns: 68px minmax(0, 1fr) !important;
        gap: 16px !important;
        align-items: center !important;
    }

    .analysis-icon {
        width: 64px !important;
        height: 64px !important;
        font-size: 1.95rem !important;
    }

    .analysis-value {
        font-size: 2rem !important;
        line-height: 1 !important;
    }

    .analysis-unit {
        font-size: 0.92rem !important;
        margin-left: 4px;
    }

    .analysis-badge {
        min-width: 96px !important;
        margin-top: 14px !important;
        padding: 8px 16px !important;
        font-size: 0.84rem !important;
    }

    .analysis-rule {
        min-height: auto !important;
        margin-top: 17px !important;
        font-size: 0.88rem !important;
        line-height: 1.35 !important;
    }

    .conclusion-analysis-card {
        display: grid !important;
        grid-template-columns: 68px minmax(0, 1fr) !important;
        gap: 16px !important;
        align-items: center !important;
    }

    .conclusion-analysis-card .analysis-title {
        text-align: center !important;
        margin-bottom: 18px !important;
        min-height: auto !important;
        color: #087f5b !important;
    }

    .conclusion-analysis-card h3 {
        font-size: 1.22rem !important;
        line-height: 1.28 !important;
        margin-bottom: 14px !important;
    }

    .conclusion-analysis-card p {
        font-size: 0.86rem !important;
        line-height: 1.55 !important;
    }

    .summary-table-wrap {
        margin-top: 2px !important;
        border-radius: 8px !important;
        box-shadow: none !important;
    }

    .summary-table {
        min-width: 1060px !important;
        font-size: 0.88rem !important;
    }

    .summary-table th {
        padding: 14px 15px !important;
        font-size: 0.86rem !important;
        font-weight: 850 !important;
    }

    .summary-table td {
        padding: 16px 15px !important;
        font-size: 0.88rem !important;
        line-height: 1.35 !important;
    }

    .criteria-grid {
        grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
        gap: 1rem !important;
    }

    .criteria-card {
        min-height: 126px !important;
        padding: 20px 24px !important;
        grid-template-columns: 70px 1fr !important;
        border-radius: 8px !important;
        box-shadow: none !important;
    }

    .criteria-card h4 {
        margin-bottom: 8px !important;
        font-size: 0.92rem !important;
    }

    .criteria-card ul {
        font-size: 0.86rem !important;
        line-height: 1.6 !important;
    }

    .download-panel {
        margin-top: 28px !important;
        padding: 20px 26px !important;
        min-height: 88px;
        grid-template-columns: 70px 1fr 250px !important;
        border-radius: 8px !important;
    }

    .recommendation-panel {
        margin: 0 0 8px 0 !important;
        padding: 20px 24px !important;
    }

    .recommendation-list {
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
    }

    @media (max-width: 1100px) {
        .analysis-card,
        .conclusion-analysis-card {
            height: auto !important;
            min-height: 190px !important;
        }

        .criteria-grid,
        .recommendation-list {
            grid-template-columns: 1fr !important;
        }
    }

    @media (max-width: 768px) {
        [data-testid="stSidebar"],
        [data-testid="stSidebar"] > div:first-child {
            width: 100% !important;
            max-width: none !important;
        }

        .header-section {
            grid-template-columns: 1fr !important;
            margin-left: -1rem !important;
            margin-right: -1rem !important;
            padding: 28px 22px !important;
        }

        .download-panel {
            grid-template-columns: 1fr !important;
        }
    }
    </style>
""", unsafe_allow_html=True)

# Final minimalis: ukuran font lebih kecil, jarak lebih presisi, dan grid kartu stabil.
st.markdown("""
    <style>
    .main .block-container {
        max-width: 1240px;
        padding-left: 24px !important;
        padding-right: 24px !important;
    }

    .header-section {
        min-height: 172px !important;
        padding: 28px 38px !important;
        margin-left: -24px !important;
        margin-right: -24px !important;
        gap: 20px !important;
        grid-template-columns: 82px minmax(0, 1fr) !important;
    }

    .hero-icon {
        width: 76px !important;
        height: 76px !important;
        font-size: 2.45rem !important;
    }

    .header-section h1 {
        font-size: 2.18rem !important;
        line-height: 1.08 !important;
        margin-bottom: 6px !important;
    }

    .header-section h2 {
        font-size: 1.38rem !important;
        line-height: 1.18 !important;
        margin-bottom: 8px !important;
    }

    .header-section p {
        font-size: 0.88rem !important;
        line-height: 1.55 !important;
    }

    .section-title {
        margin: 22px 0 12px 0 !important;
        font-size: 1rem !important;
        gap: 8px !important;
    }

    .section-icon {
        width: 24px !important;
        height: 24px !important;
        font-size: 1rem !important;
    }

    .analysis-grid {
        display: grid !important;
        grid-template-columns: repeat(4, minmax(0, 1fr)) !important;
        gap: 14px !important;
        align-items: stretch !important;
    }

    .analysis-card,
    .conclusion-analysis-card {
        height: 168px !important;
        min-height: 168px !important;
        padding: 16px 16px !important;
        border-radius: 8px !important;
        box-shadow: none !important;
        overflow: hidden !important;
    }

    .analysis-title {
        min-height: 20px !important;
        margin: 0 0 14px 0 !important;
        font-size: 0.78rem !important;
        line-height: 1.25 !important;
        font-weight: 850 !important;
        text-align: center !important;
    }

    .analysis-body {
        grid-template-columns: 54px minmax(0, 1fr) !important;
        gap: 12px !important;
    }

    .analysis-icon {
        width: 52px !important;
        height: 52px !important;
        font-size: 1.55rem !important;
    }

    .analysis-value {
        font-size: 1.58rem !important;
        line-height: 1 !important;
    }

    .analysis-unit {
        font-size: 0.78rem !important;
    }

    .analysis-badge {
        min-width: 78px !important;
        margin-top: 10px !important;
        padding: 7px 13px !important;
        font-size: 0.72rem !important;
    }

    .analysis-rule {
        margin-top: 12px !important;
        font-size: 0.78rem !important;
        line-height: 1.35 !important;
    }

    .conclusion-analysis-card {
        grid-template-columns: 54px minmax(0, 1fr) !important;
        gap: 12px !important;
        align-items: center !important;
    }

    .conclusion-title {
        text-align: left !important;
        color: #087f5b !important;
        margin-bottom: 10px !important;
    }

    .conclusion-analysis-card h3 {
        font-size: 1rem !important;
        line-height: 1.28 !important;
        margin: 0 0 9px 0 !important;
    }

    .conclusion-analysis-card p {
        font-size: 0.76rem !important;
        line-height: 1.45 !important;
    }

    .summary-table {
        min-width: 980px !important;
        font-size: 0.8rem !important;
    }

    .summary-table th {
        padding: 12px 12px !important;
        font-size: 0.78rem !important;
    }

    .summary-table td {
        padding: 13px 12px !important;
        font-size: 0.8rem !important;
    }

    .table-badge {
        min-height: 24px !important;
        min-width: 62px !important;
        padding: 0 9px !important;
        font-size: 0.7rem !important;
    }

    .criteria-grid {
        gap: 14px !important;
    }

    .criteria-card {
        min-height: 112px !important;
        padding: 16px 18px !important;
        grid-template-columns: 54px 1fr !important;
        gap: 14px !important;
    }

    .criteria-card h4 {
        font-size: 0.82rem !important;
        margin-bottom: 6px !important;
    }

    .criteria-card ul {
        font-size: 0.76rem !important;
        line-height: 1.55 !important;
    }

    .download-panel {
        min-height: 76px !important;
        margin-top: 22px !important;
        padding: 16px 22px !important;
        grid-template-columns: 54px 1fr 220px !important;
        gap: 14px !important;
    }

    .download-panel h3 {
        font-size: 0.9rem !important;
        margin-bottom: 4px !important;
    }

    .download-panel p {
        font-size: 0.78rem !important;
    }

    .stDownloadButton > button {
        min-height: 42px !important;
        font-size: 0.86rem !important;
    }

    .recommendation-panel {
        padding: 16px 18px !important;
    }

    .recommendation-head {
        font-size: 0.92rem !important;
        margin-bottom: 12px !important;
    }

    .recommendation-item {
        padding: 12px !important;
        font-size: 0.78rem !important;
        line-height: 1.5 !important;
    }

    @media (max-width: 1120px) {
        .analysis-grid {
            grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        }
    }

    @media (max-width: 760px) {
        .analysis-grid,
        .criteria-grid,
        .download-panel {
            grid-template-columns: 1fr !important;
        }

        .analysis-card,
        .conclusion-analysis-card {
            height: auto !important;
            min-height: 150px !important;
        }
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
    <div class="header-section">
        <div class="hero-icon">💧</div>
        <div>
            <h1>Pengolahan Data Kualitas Air</h1>
            <h2>Menggunakan Metode Perhitungan TSS, TDS, dan pH</h2>
            <p>Aplikasi ini digunakan untuk menghitung dan mengevaluasi kualitas air berdasarkan parameter TSS (Total Suspended Solids), TDS (Total Dissolved Solids), dan pH.</p>
        </div>
    </div>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="description-box">
        <p>Analisis kualitas air berdasarkan parameter <strong>TSS</strong>, <strong>TDS</strong>, dan <strong>pH</strong>. Data sampel ditampilkan dalam ringkasan yang rapi agar hasil pengukuran mudah dibandingkan.</p>
        <span class="description-pill">TSS | TDS | pH</span>
    </div>
""", unsafe_allow_html=True)

# ==================== FUNGSI KLASIFIKASI ====================

def klasifikasi_ph(ph):
    """Klasifikasi nilai pH"""
    if ph < 6.5:
        return "Asam", "Tidak Sesuai Standar"
    elif 6.5 <= ph <= 8.5:
        return "Normal", "Sesuai Standar"
    else:
        return "Basa", "Tidak Sesuai Standar"

def klasifikasi_tds(tds):
    """Klasifikasi nilai TDS"""
    if tds <= 500:
        return "Baik"
    elif 501 <= tds <= 1000:
        return "Sedang"
    else:
        return "Buruk"

def klasifikasi_tss(tss):
    """Klasifikasi nilai TSS"""
    if tss <= 50:
        return "Baik"
    elif 51 <= tss <= 150:
        return "Sedang"
    else:
        return "Buruk"

def kesimpulan_kualitas_air(ph_status, tds_status, tss_status):
    """Menentukan kesimpulan umum kualitas air"""
    # Status: Baik/Normal, Sedang, Tidak Sesuai/Buruk
    
    status_list = [ph_status, tds_status, tss_status]
    
    # Jika ada yang buruk atau tidak sesuai standar
    if "Buruk" in status_list or "Tidak Sesuai" in status_list:
        if ph_status == "Tidak Sesuai Standar" or "Buruk" in status_list:
            return "Kualitas air tidak layak dan perlu pengolahan lebih lanjut", "bad"
    
    # Jika ada yang sedang
    if "Sedang" in status_list:
        return "Kualitas air perlu diperhatikan", "medium"
    
    # Jika semua baik/normal
    return "Kualitas air tergolong baik", "good"

def render_section_title(title, icon):
    """Menampilkan judul section dengan icon yang seragam."""
    safe_title = escape(str(title))
    safe_icon = escape(str(icon))
    st.markdown(f"""
        <h2 class="section-title">
            <span class="section-icon">{safe_icon}</span>
            <span>{safe_title}</span>
        </h2>
    """, unsafe_allow_html=True)

def render_stat_card(label, value, note="", icon="•"):
    """Menampilkan ringkasan data dalam kartu visual yang konsisten."""
    safe_label = escape(str(label))
    safe_value = escape(str(value))
    safe_note = escape(str(note))
    safe_icon = escape(str(icon))
    st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label"><span class="stat-icon">{safe_icon}</span>{safe_label}</div>
            <div class="stat-value">{safe_value}</div>
            <div class="stat-note">{safe_note}</div>
        </div>
    """, unsafe_allow_html=True)

def render_summary_table(rows):
    """Menampilkan tabel ringkasan dengan spacing dan badge status yang konsisten."""
    table_rows = []
    for row in rows:
        status = str(row["Status"])
        status_lower = status.lower()
        if "baik" in status_lower or "sesuai" in status_lower:
            badge_class = "badge-good"
        elif "sedang" in status_lower:
            badge_class = "badge-medium"
        else:
            badge_class = "badge-bad"

        table_rows.append(f"""
            <tr>
                <td>{escape(str(row["Parameter"]))}</td>
                <td>{escape(str(row["Nilai"]))}</td>
                <td>{escape(str(row["Klasifikasi"]))}</td>
                <td><span class="table-badge {badge_class}">{escape(status)}</span></td>
            </tr>
        """)

    st.markdown(f"""
        <div class="summary-table-wrap">
            <table class="summary-table">
                <thead>
                    <tr>
                        <th>Parameter</th>
                        <th>Nilai</th>
                        <th>Klasifikasi</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    {''.join(table_rows)}
                </tbody>
            </table>
        </div>
    """, unsafe_allow_html=True)

def render_analysis_card(title, value, unit, badge, rule, icon, color_class):
    safe_title = escape(str(title))
    safe_value = escape(str(value))
    safe_unit = escape(str(unit))
    safe_badge = escape(str(badge).upper())
    safe_rule = escape(str(rule))
    safe_icon = escape(str(icon))
    badge_lower = str(badge).lower()
    if "baik" in badge_lower or "normal" in badge_lower:
        badge_class = "badge-good"
    elif "sedang" in badge_lower:
        badge_class = "badge-medium"
    else:
        badge_class = "badge-bad"

    st.markdown(f"""
        <div class="analysis-card {color_class}">
            <div class="analysis-title">{safe_title}</div>
            <div class="analysis-body">
                <div class="analysis-icon icon-{color_class.replace("card-", "")}">{safe_icon}</div>
                <div>
                    <div><span class="analysis-value">{safe_value}</span><span class="analysis-unit">{safe_unit}</span></div>
                    <div class="analysis-badge {badge_class}">{safe_badge}</div>
                </div>
            </div>
            <div class="analysis-rule">{safe_rule}</div>
        </div>
    """, unsafe_allow_html=True)

def build_analysis_card_html(title, value, unit, badge, rule, icon, color_class):
    safe_title = escape(str(title))
    safe_value = escape(str(value))
    safe_unit = escape(str(unit))
    safe_badge = escape(str(badge).upper())
    safe_rule = escape(str(rule))
    safe_icon = escape(str(icon))
    badge_lower = str(badge).lower()
    if "baik" in badge_lower or "normal" in badge_lower:
        badge_class = "badge-good"
    elif "sedang" in badge_lower:
        badge_class = "badge-medium"
    else:
        badge_class = "badge-bad"

    icon_class = color_class.replace("card-", "")
    return (
        f'<div class="analysis-card {color_class}">'
        f'<div class="analysis-title">{safe_title}</div>'
        f'<div class="analysis-body">'
        f'<div class="analysis-icon icon-{icon_class}">{safe_icon}</div>'
        f'<div>'
        f'<div><span class="analysis-value">{safe_value}</span><span class="analysis-unit">{safe_unit}</span></div>'
        f'<div class="analysis-badge {badge_class}">{safe_badge}</div>'
        f'</div>'
        f'</div>'
        f'<div class="analysis-rule">{safe_rule}</div>'
        f'</div>'
    )

def render_conclusion_analysis(kesimpulan, kesimpulan_type):
    safe_kesimpulan = escape(str(kesimpulan))
    if kesimpulan_type == "good":
        icon = "✓"
        note = "Semua parameter berada dalam kisaran yang baik/normal."
    elif kesimpulan_type == "medium":
        icon = "!"
        note = "Ada parameter yang perlu diperhatikan dan dipantau kembali."
    else:
        icon = "!"
        note = "Ada parameter yang melewati batas dan perlu pengolahan lanjutan."

    st.markdown(f"""
        <div class="conclusion-analysis-card card-green">
            <div class="analysis-icon icon-green">{icon}</div>
            <div>
                <div class="analysis-title" style="text-align:left;color:#087f5b;margin-bottom:14px;">KESIMPULAN</div>
                <h3>{safe_kesimpulan}</h3>
                <p>{escape(note)}</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

def build_conclusion_card_html(kesimpulan, kesimpulan_type):
    safe_kesimpulan = escape(str(kesimpulan))
    if kesimpulan_type == "good":
        icon = "✓"
        note = "Semua parameter berada dalam kisaran yang baik/normal."
    elif kesimpulan_type == "medium":
        icon = "!"
        note = "Ada parameter yang perlu diperhatikan dan dipantau kembali."
    else:
        icon = "!"
        note = "Ada parameter yang melewati batas dan perlu pengolahan lanjutan."

    return (
        '<div class="conclusion-analysis-card card-green">'
        f'<div class="analysis-icon icon-green">{icon}</div>'
        '<div>'
        '<div class="analysis-title conclusion-title">KESIMPULAN</div>'
        f'<h3>{safe_kesimpulan}</h3>'
        f'<p>{escape(note)}</p>'
        '</div>'
        '</div>'
    )

def render_criteria_cards():
    st.markdown("""
        <div class="criteria-grid">
            <div class="criteria-card card-blue">
                <div class="analysis-icon icon-blue">🌧️</div>
                <div>
                    <h4>TSS (mg/L)</h4>
                    <ul>
                        <li>≤ 50 mg/L = Baik</li>
                        <li>51 - 150 mg/L = Sedang</li>
                        <li>&gt; 150 mg/L = Buruk</li>
                    </ul>
                </div>
            </div>
            <div class="criteria-card card-orange">
                <div class="analysis-icon icon-orange">💧</div>
                <div>
                    <h4>TDS (mg/L)</h4>
                    <ul>
                        <li>≤ 500 mg/L = Baik</li>
                        <li>501 - 1000 mg/L = Sedang</li>
                        <li>&gt; 1000 mg/L = Buruk</li>
                    </ul>
                </div>
            </div>
            <div class="criteria-card card-purple">
                <div class="analysis-icon icon-purple">🧪</div>
                <div>
                    <h4>pH</h4>
                    <ul>
                        <li>pH &lt; 6.5 = Asam</li>
                        <li>6.5 - 8.5 = Normal</li>
                        <li>pH &gt; 8.5 = Basa</li>
                    </ul>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

def buat_rekomendasi(tss_status, tds_status, ph_jenis, ph_status):
    """Membuat rekomendasi otomatis jika ada parameter yang belum baik."""
    rekomendasi = []

    if tss_status == "Sedang":
        rekomendasi.append("TSS berada pada kategori sedang. Lakukan penyaringan awal, pengendapan, atau filtrasi untuk mengurangi padatan tersuspensi.")
    elif tss_status == "Buruk":
        rekomendasi.append("TSS berada pada kategori buruk. Air perlu proses pengendapan, koagulasi-flokulasi, dan filtrasi sebelum digunakan.")

    if tds_status == "Sedang":
        rekomendasi.append("TDS berada pada kategori sedang. Periksa sumber mineral/garam terlarut dan pertimbangkan filtrasi karbon atau sistem penjernihan tambahan.")
    elif tds_status == "Buruk":
        rekomendasi.append("TDS berada pada kategori buruk. Gunakan pengolahan seperti reverse osmosis, distilasi, atau demineralisasi untuk menurunkan zat terlarut.")

    if ph_status != "Sesuai Standar":
        if ph_jenis == "Asam":
            rekomendasi.append("pH terlalu asam. Lakukan penyesuaian pH dengan bahan penetral yang aman dan uji ulang sampai berada pada rentang 6.5-8.5.")
        else:
            rekomendasi.append("pH terlalu basa. Lakukan penyesuaian pH secara bertahap dan uji ulang sampai berada pada rentang 6.5-8.5.")

    if rekomendasi:
        rekomendasi.append("Uji ulang sampel setelah proses pengolahan untuk memastikan semua parameter sudah masuk kategori baik/normal.")

    return rekomendasi

def render_rekomendasi(rekomendasi):
    if not rekomendasi:
        return

    items = []
    for index, item in enumerate(rekomendasi, start=1):
        items.append(
            f'<li class="recommendation-item">'
            f'<span class="recommendation-icon">{index}</span>'
            f'<span>{escape(item)}</span>'
            f'</li>'
        )

    recommendation_html = (
        '<div class="recommendation-panel">'
        '<div class="recommendation-head">⚠️ Rekomendasi Perbaikan Kualitas Air</div>'
        '<ul class="recommendation-list">'
        f'{"".join(items)}'
        '</ul>'
        '</div>'
    )
    st.markdown(recommendation_html, unsafe_allow_html=True)

# ==================== SIDEBAR INPUT ====================

st.sidebar.markdown("""
    <div class="sidebar-brand">
        <div class="brand-icon">💧</div>
        <div>
            <div class="brand-title">Kualitas Air</div>
            <div class="brand-subtitle">Analyzer</div>
        </div>
    </div>
    <div class="sidebar-nav">🏠 <span>Beranda</span></div>
""", unsafe_allow_html=True)

st.sidebar.markdown('<div class="sidebar-title"><span class="sidebar-title-icon">⚙️</span><span>Input Data Sampel</span></div>', unsafe_allow_html=True)
st.sidebar.markdown("""
    <div class="sidebar-helper">
        <strong>💡 Rentang aman:</strong> pH 6.5-8.5, TSS sampai 50 mg/L, TDS sampai 500 mg/L.
    </div>
""", unsafe_allow_html=True)
st.sidebar.markdown("")

nama_sampel = st.sidebar.text_input(
    "Nama Sampel",
    placeholder="Sumur, Danau, Sungai, dll",
    value="Sampel 1"
)

tss_value = st.sidebar.number_input(
    "TSS (mg/L)",
    min_value=0.0,
    max_value=1000.0,
    value=50.0,
    step=5.0
)

tds_value = st.sidebar.number_input(
    "TDS (mg/L)",
    min_value=0.0,
    max_value=2000.0,
    value=500.0,
    step=50.0
)

ph_value = st.sidebar.number_input(
    "pH (0-14)",
    min_value=0.0,
    max_value=14.0,
    value=7.0,
    step=0.1
)

st.sidebar.markdown("---")

proses_button = st.sidebar.button(
    "🔎 Analisis Data",
    use_container_width=True,
    type="primary"
)

if proses_button:
    st.session_state["analisis_dijalankan"] = True
    st.session_state["data_analisis"] = {
        "nama_sampel": nama_sampel,
        "tss_value": tss_value,
        "tds_value": tds_value,
        "ph_value": ph_value,
    }

st.sidebar.markdown("""
    <div class="sidebar-about">
        <div class="sidebar-about-title">Tentang Aplikasi</div>
        Aplikasi ini dibuat untuk membantu mengolah data kualitas air dengan metode perhitungan TSS, TDS, dan pH secara cepat dan akurat.
    </div>
""", unsafe_allow_html=True)

# ==================== PROSES DAN TAMPILKAN HASIL ====================

if st.session_state.get("analisis_dijalankan", False) and "data_analisis" in st.session_state:
    data_analisis = st.session_state["data_analisis"]
    nama_sampel_hasil = data_analisis["nama_sampel"]
    tss_hasil = data_analisis["tss_value"]
    tds_hasil = data_analisis["tds_value"]
    ph_hasil = data_analisis["ph_value"]

    # Klasifikasi setiap parameter
    ph_jenis, ph_status = klasifikasi_ph(ph_hasil)
    tds_jenis = klasifikasi_tds(tds_hasil)
    tss_jenis = klasifikasi_tss(tss_hasil)
    
    # Kesimpulan umum
    kesimpulan, kesimpulan_type = kesimpulan_kualitas_air(ph_status, tds_jenis, tss_jenis)
    
    # ========== HASIL ANALISIS ==========
    render_section_title("Hasil Analisis", "📊")
    analysis_cards_html = [
        build_analysis_card_html(
            "TSS (Total Suspended Solids)",
            f"{tss_hasil:.0f}",
            "mg/L",
            tss_jenis,
            "≤ 50 mg/L = Baik",
            "🌧️",
            "card-blue"
        ),
        build_analysis_card_html(
            "TDS (Total Dissolved Solids)",
            f"{tds_hasil:.0f}",
            "mg/L",
            tds_jenis,
            "≤ 500 mg/L = Baik",
            "💧",
            "card-orange"
        ),
        build_analysis_card_html(
            "pH",
            f"{ph_hasil:.2f}",
            "",
            ph_jenis,
            "6.5 - 8.5 = Normal",
            "🧪",
            "card-purple"
        ),
        build_conclusion_card_html(kesimpulan, kesimpulan_type)
    ]
    st.markdown(f'<div class="analysis-grid">{"".join(analysis_cards_html)}</div>', unsafe_allow_html=True)

    rekomendasi = buat_rekomendasi(tss_jenis, tds_jenis, ph_jenis, ph_status)
    if rekomendasi:
        render_section_title("Rekomendasi", "⚠️")
        render_rekomendasi(rekomendasi)
    
    # ========== TABEL ==========
    render_section_title("Ringkasan Data", "📋")
    
    hasil_data = {
        "Parameter": ["Nama Sampel", "TSS (mg/L)", "Klasifikasi TSS", "TDS (mg/L)", "Klasifikasi TDS", "pH", "Klasifikasi pH", "Kesimpulan"],
        "Nilai": [nama_sampel_hasil, f"{tss_hasil:.0f}", tss_jenis, f"{tds_hasil:.0f}", tds_jenis, f"{ph_hasil:.2f}", ph_jenis, kesimpulan],
        "Klasifikasi": ["-", tss_jenis, tss_jenis, tds_jenis, tds_jenis, ph_jenis, ph_jenis, kesimpulan_type],
        "Status": ["Data Sampel", tss_jenis, tss_jenis, tds_jenis, tds_jenis, ph_status, ph_status, kesimpulan]
    }
    
    df_hasil = pd.DataFrame(hasil_data)
    st.markdown(f"""
        <div class="summary-table-wrap">
            <table class="summary-table">
                <thead>
                    <tr>
                        <th>Nama Sampel</th>
                        <th>TSS (mg/L)</th>
                        <th>Klasifikasi TSS</th>
                        <th>TDS (mg/L)</th>
                        <th>Klasifikasi TDS</th>
                        <th>pH</th>
                        <th>Klasifikasi pH</th>
                        <th>Kesimpulan</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>{escape(nama_sampel_hasil)}</td>
                        <td>{tss_hasil:.0f}</td>
                        <td><span class="table-badge badge-{'good' if tss_jenis == 'Baik' else 'medium' if tss_jenis == 'Sedang' else 'bad'}">{escape(tss_jenis.upper())}</span></td>
                        <td>{tds_hasil:.0f}</td>
                        <td><span class="table-badge badge-{'good' if tds_jenis == 'Baik' else 'medium' if tds_jenis == 'Sedang' else 'bad'}">{escape(tds_jenis.upper())}</span></td>
                        <td>{ph_hasil:.2f}</td>
                        <td><span class="table-badge badge-{'good' if ph_status == 'Sesuai Standar' else 'bad'}">{escape(ph_jenis.upper())}</span></td>
                        <td>{escape(kesimpulan)}</td>
                    </tr>
                </tbody>
            </table>
        </div>
    """, unsafe_allow_html=True)

    # ========== KRITERIA ==========
    render_section_title("Kriteria Klasifikasi", "📥")
    render_criteria_cards()
    
    # ========== DOWNLOAD ==========
    st.markdown("""
        <div class="download-panel">
            <div class="analysis-icon icon-green">⬇️</div>
            <div>
                <h3>Unduh Hasil Analisis</h3>
                <p>Download hasil analisis dalam format CSV untuk dokumentasi lebih lanjut.</p>
            </div>
            <div>
    """, unsafe_allow_html=True)
    
    df_download = pd.DataFrame({
        "Nama Sampel": [nama_sampel_hasil],
        "Tanggal": [datetime.now().strftime("%d/%m/%Y")],
        "Waktu": [datetime.now().strftime("%H:%M:%S")],
        "TSS (mg/L)": [tss_hasil],
        "TDS (mg/L)": [tds_hasil],
        "pH": [ph_hasil],
        "Klasifikasi TSS": [tss_jenis],
        "Klasifikasi TDS": [tds_jenis],
        "Klasifikasi pH": [ph_jenis],
        "Status pH": [ph_status],
        "Kesimpulan": [kesimpulan],
        "Rekomendasi": [" | ".join(rekomendasi) if rekomendasi else "Tidak ada rekomendasi khusus"]
    })
    
    csv_buffer = io.StringIO()
    df_download.to_csv(csv_buffer, index=False, encoding='utf-8-sig')
    csv_data = csv_buffer.getvalue()
    
    st.download_button(
        label="⬇️ Download CSV",
        data=csv_data,
        file_name=f"analisis_air_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv",
        use_container_width=True
    )
    st.markdown("</div></div>", unsafe_allow_html=True)

else:
    # Tampilan default
    st.markdown('<div class="info-message"><span class="section-icon">💧</span><span>Masukkan data di sidebar dan klik "Analisis Data" untuk melihat hasil.</span></div>', unsafe_allow_html=True)
    
    # Panduan
    render_section_title("Kriteria Klasifikasi", "📥")
    render_criteria_cards()

# Footer
st.markdown("""
<div class="footer-section">
    <p>Analisis Kualitas Air • Logika Pemrograman Komputer</p>
    <p>Powered by Streamlit</p>
</div>
""", unsafe_allow_html=True)
