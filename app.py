"""
COMPUTATIONAL TOOLS FOR DRUG DISCOVERY
Interactive Learning Platform - Best Visual Experience

For GM sir - Student Learning Platform
"""
import streamlit as st
import pandas as pd
import requests
import json
from datetime import datetime

st.set_page_config(
    page_title="Computational Drug Discovery Tools",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Best aesthetic dark theme with glassmorphism
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');
    
    :root {
        --bg-primary: #0a0a14;
        --bg-secondary: #12121f;
        --bg-card: rgba(25, 25, 45, 0.7);
        --bg-glass: rgba(255, 255, 255, 0.05);
        --accent-primary: #6366f1;
        --accent-secondary: #8b5cf6;
        --accent-cyan: #06b6d4;
        --accent-emerald: #10b981;
        --accent-rose: #f43f5e;
        --accent-amber: #f59e0b;
        --accent-gradient: linear-gradient(135deg, #6366f1, #8b5cf6, #d946ef);
        --text-primary: #f8fafc;
        --text-secondary: #94a3b8;
        --text-muted: #64748b;
        --border-glow: rgba(99, 102, 241, 0.3);
    }
    
    * {
        font-family: 'Poppins', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    .stApp {
        background: var(--bg-primary);
        color: var(--text-primary);
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: var(--bg-primary); }
    ::-webkit-scrollbar-thumb { background: var(--accent-primary); border-radius: 3px; }
    
    /* Headers */
    .hero-header {
        background: var(--accent-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 800;
        text-align: center;
        padding: 2rem 0 1rem;
        letter-spacing: -0.02em;
    }
    
    .section-title {
        background: linear-gradient(135deg, #06b6d4, #10b981);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 1.8rem;
        font-weight: 700;
        padding: 1rem 0 0.5rem;
    }
    
    /* Glassmorphism Cards */
    .glass-card {
        background: var(--bg-glass);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 1.5rem;
        margin: 0.75rem 0;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        border-color: var(--accent-primary);
        box-shadow: 0 20px 60px rgba(99, 102, 241, 0.2);
    }
    
    .tool-card {
        background: linear-gradient(145deg, rgba(30, 30, 60, 0.8), rgba(20, 20, 40, 0.9));
        border-radius: 16px;
        padding: 1.25rem;
        margin: 0.5rem 0;
        border-left: 4px solid;
        border-image: var(--accent-gradient) 1;
        transition: all 0.3s ease;
    }
    
    .tool-card:hover {
        transform: translateX(10px);
        background: linear-gradient(145deg, rgba(40, 40, 80, 0.9), rgba(30, 30, 60, 0.95));
    }
    
    .code-block {
        background: rgba(0, 0, 0, 0.5);
        border-radius: 12px;
        padding: 1rem;
        font-family: 'Fira Code', 'Monaco', monospace;
        font-size: 0.85rem;
        color: #10b981;
        border: 1px solid rgba(16, 185, 129, 0.2);
        overflow-x: auto;
    }
    
    .info-badge {
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        color: white;
        padding: 0.3rem 1rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        display: inline-block;
    }
    
    .feature-tag {
        background: rgba(6, 182, 212, 0.2);
        color: #06b6d4;
        padding: 0.2rem 0.6rem;
        border-radius: 8px;
        font-size: 0.75rem;
        margin: 0.15rem;
        display: inline-block;
        border: 1px solid rgba(6, 182, 212, 0.3);
    }
    
    .step-indicator {
        background: var(--accent-gradient);
        color: white;
        width: 30px;
        height: 30px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        margin-right: 0.5rem;
    }
    
    .metric-box {
        background: var(--bg-glass);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        border: 1px solid rgba(255,255,255,0.1);
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 800;
        background: var(--accent-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .metric-label {
        color: var(--text-secondary);
        font-size: 0.85rem;
        font-weight: 500;
    }
    
    /* Interactive Elements */
    .interactive-demo {
        background: linear-gradient(145deg, #1a1a2e, #0f0f1a);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
        border: 2px dashed var(--accent-cyan);
    }
    
    .tab-custom {
        background: rgba(99, 102, 241, 0.1);
        border-radius: 10px;
        padding: 0.75rem 1.5rem;
        margin: 0.25rem;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .tab-custom:hover, .tab-custom.active {
        background: var(--accent-gradient);
        color: white;
    }
    
    /* Sidebar */
    .stSidebar { background: var(--bg-secondary) !important; }
    
    /* Buttons */
    .stButton > button {
        background: var(--accent-gradient);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.6rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(99, 102, 241, 0.5);
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: var(--bg-glass);
        border-radius: 12px;
        color: var(--text-primary);
        font-weight: 500;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 2rem;
        color: var(--text-muted);
        border-top: 1px solid rgba(255,255,255,0.1);
        margin-top: 3rem;
    }
    
    /* Animations */
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }
    
    .animate-in { animation: fadeInUp 0.5s ease forwards; }
    .pulse { animation: pulse 2s infinite; }
    
    /* Code Copy Button */
    .copy-btn {
        background: rgba(16, 185, 129, 0.2);
        color: #10b981;
        border: 1px solid rgba(16, 185, 129, 0.3);
        border-radius: 8px;
        padding: 0.3rem 0.8rem;
        font-size: 0.8rem;
        cursor: pointer;
        transition: all 0.3s;
    }
    
    .copy-btn:hover {
        background: rgba(16, 185, 129, 0.3);
        transform: scale(1.05);
    }
    
    /* Progress Bar */
    .progress-container {
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
        height: 8px;
        overflow: hidden;
    }
    
    .progress-bar {
        background: var(--accent-gradient);
        height: 100%;
        border-radius: 10px;
        transition: width 1s ease;
    }
    
    /* Tool Grid */
    .tool-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="hero-header">🔬 COMPUTATIONAL DRUG DISCOVERY TOOLS</h1>', unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; padding: 1rem 0;">
    <span style="background: linear-gradient(135deg, #06b6d4, #10b981); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size: 1.2rem;">
        Interactive Learning Platform for Students | Hands-on Scripts & Demos
    </span>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Import computational tools library
from computational_tools_lib import *

# Sidebar Navigation
st.sidebar.markdown("""
<div style="text-align: center; padding: 1rem; background: var(--accent-gradient); border-radius: 16px; margin-bottom: 1rem;">
    <h2 style="color: white; margin: 0;">🧪 TOOLS MODULES</h2>
</div>
""", unsafe_allow_html=True)

modules = [
    "1️⃣ Visualization",
    "2️⃣ Molecular Docking",
    "3️⃣ Molecular Dynamics",
    "4️⃣ QSAR & Machine Learning",
    "5️⃣ ADMET Prediction",
    "6️⃣ Retrosynthesis",
    "7️⃣ Virtual Screening",
    "8️⃣ Protein Structure",
    "9️⃣ Analysis & Scripts",
    "📚 Tutorial Catalog",
]

selected = st.sidebar.radio("Select Module:", modules)

# Quick stats
st.sidebar.markdown("---")
st.sidebar.markdown("""
<div style="padding: 1rem; background: var(--bg-glass); border-radius: 12px; margin-top: 1rem;">
    <h4 style="color: #06b6d4;">📊 PLATFORM STATS</h4>
    <div style="display: grid; gap: 0.5rem;">
        <div class="metric-box" style="padding: 0.75rem;">
            <div class="metric-value" style="font-size: 1.5rem;">50+</div>
            <div class="metric-label">Scripts</div>
        </div>
        <div class="metric-box" style="padding: 0.75rem;">
            <div class="metric-value" style="font-size: 1.5rem;">9</div>
            <div class="metric-label">Modules</div>
        </div>
        <div class="metric-box" style="padding: 0.75rem;">
            <div class="metric-value" style="font-size: 1.5rem;">15</div>
            <div class="metric-label">Tools</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ============================================
# MODULE 1: VISUALIZATION
# ============================================
if selected == "1️⃣ Visualization":
    st.markdown("## 🎨 MODULE 1: MOLECULAR VISUALIZATION TOOLS", unsafe_allow_html=False)
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        for name, tool in list(MOLECULAR_VISUALIZATION_TOOLS.items())[:2]:
            with st.container():
                st.markdown(f"""
                <div class="glass-card">
                    <h3 style="color: #6366f1; margin-bottom: 0.5rem;">{name}</h3>
                    <p style="color: var(--text-secondary); font-size: 0.9rem;">{tool['description']}</p>
                    <div style="margin: 0.75rem 0;">
                        <span class="info-badge">{tool['language']}</span>
                    </div>
                    <h4 style="color: #06b6d4; font-size: 0.9rem;">Key Features:</h4>
                    <div style="margin: 0.5rem 0;">
                        {"".join([f'<span class="feature-tag">{f}</span>' for f in tool['key_features'][:4]])}
                    </div>
                </div>
                """, unsafe_allow_html=True)
    
    with col2:
        for name, tool in list(MOLECULAR_VISUALIZATION_TOOLS.items())[2:4]:
            with st.container():
                st.markdown(f"""
                <div class="glass-card">
                    <h3 style="color: #6366f1; margin-bottom: 0.5rem;">{name}</h3>
                    <p style="color: var(--text-secondary); font-size: 0.9rem;">{tool['description']}</p>
                    <div style="margin: 0.75rem 0;">
                        <span class="info-badge">{tool['language']}</span>
                    </div>
                    <h4 style="color: #06b6d4; font-size: 0.9rem;">Key Features:</h4>
                    <div style="margin: 0.5rem 0;">
                        {"".join([f'<span class="feature-tag">{f}</span>' for f in tool['key_features'][:4]])}
                    </div>
                </div>
                """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="glass-card" style="height: 100%;">
            <h3 style="color: #10b981;">🧪 Interactive Demo Steps</h3>
            <div style="margin: 1rem 0;">
                <div class="step-indicator">1</div><span style="color: var(--text-secondary);">Load molecule (PDB/SMILES)</span><br><br>
                <div class="step-indicator">2</div><span style="color: var(--text-secondary);">Choose visualization style</span><br><br>
                <div class="step-indicator">3</div><span style="color: var(--text-secondary);">Apply colors & labels</span><br><br>
                <div class="step-indicator">4</div><span style="color: var(--text-secondary);">Add measurements</span><br><br>
                <div class="step-indicator">5</div><span style="color: var(--text-secondary);">Export high-quality image</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📜 Example Scripts")
    
    for name, tool in MOLECULAR_VISUALIZATION_TOOLS.items():
        with st.expander(f"**{name}** - Click to see script"):
            st.markdown(f"**Language:** `{tool['language']}`")
            st.markdown(f"**Installation:** `{tool['installation']}`")
            st.markdown("**Example Code:**")
            st.code(tool['example_script'], language=tool['language'].lower())

# ============================================
# MODULE 2: MOLECULAR DOCKING
# ============================================
elif selected == "2️⃣ Molecular Docking":
    st.markdown("## 🎯 MODULE 2: MOLECULAR DOCKING TOOLS", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: #6366f1;">🎯 What is Molecular Docking?</h3>
        <p style="color: var(--text-secondary);">
            <strong>Molecular docking</strong> predicts how a small molecule (drug candidate) binds to a protein target. 
            It calculates the optimal orientation and conformation (pose) of the ligand in the binding site, 
            along with a binding affinity score. Essential for structure-based drug design.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        for name, tool in list(MOLECULAR_DOCKING_TOOLS.items())[:2]:
            with st.container():
                st.markdown(f"""
                <div class="glass-card">
                    <h3 style="color: #8b5cf6;">{name}</h3>
                    <p style="color: var(--text-secondary);">{tool['description']}</p>
                    <div style="margin: 0.75rem 0;">
                        <span class="info-badge" style="background: linear-gradient(135deg, #f59e0b, #ef4444);">{tool['language']}</span>
                    </div>
                    <h4 style="color: #10b981; font-size: 0.9rem;">Features:</h4>
                    <div style="margin: 0.5rem 0;">
                        {"".join([f'<span class="feature-tag">{f}</span>' for f in tool['key_features']])}
                    </div>
                </div>
                """, unsafe_allow_html=True)
    
    with col2:
        for name, tool in list(MOLECULAR_DOCKING_TOOLS.items())[2:]:
            with st.container():
                st.markdown(f"""
                <div class="glass-card">
                    <h3 style="color: #8b5cf6;">{name}</h3>
                    <p style="color: var(--text-secondary);">{tool['description']}</p>
                    <div style="margin: 0.75rem 0;">
                        <span class="info-badge" style="background: linear-gradient(135deg, #f59e0b, #ef4444);">{tool['language']}</span>
                    </div>
                    <h4 style="color: #10b981; font-size: 0.9rem;">Features:</h4>
                    <div style="margin: 0.5rem 0;">
                        {"".join([f'<span class="feature-tag">{f}</span>' for f in tool['key_features']])}
                    </div>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📜 Docking Scripts & Docker Setup")
    
    for name, tool in MOLECULAR_DOCKING_TOOLS.items():
        with st.expander(f"**{name}** - View Python Script"):
            st.code(tool['example_script'], language="python")
            if 'docker_script' in tool:
                st.markdown("**Docker Command:**")
                st.code(tool['docker_script'], language="bash")

# ============================================
# MODULE 3: MOLECULAR DYNAMICS
# ============================================
elif selected == "3️⃣ Molecular Dynamics":
    st.markdown("## ⚡ MODULE 3: MOLECULAR DYNAMICS TOOLS", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: #06b6d4;">⚡ Molecular Dynamics (MD) Simulation</h3>
        <p style="color: var(--text-secondary);">
            MD simulates the physical movements of atoms and molecules over time, following Newton's laws of motion. 
            It captures atomic interactions, conformational changes, and protein-ligand binding kinetics - 
            crucial for understanding drug action at atomic level.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    for name, tool in MOLECULAR_DYNAMICS_TOOLS.items():
        with st.expander(f"**{name}** - {tool['description']}"):
            col1, col2 = st.columns([1, 1])
            with col1:
                st.markdown(f"""
                <div style="margin: 0.5rem 0;">
                    <span class="info-badge" style="background: linear-gradient(135deg, #06b6d4, #10b981);">{tool['language']}</span>
                    <span class="info-badge" style="background: linear-gradient(135deg, #f43f5e, #d946ef);">Features: {len(tool['key_features'])}</span>
                </div>
                <h4 style="color: #10b981;">Key Features:</h4>
                <ul style="color: var(--text-secondary);">
                    {"".join([f'<li>{f}</li>' for f in tool['key_features']])}
                </ul>
                """, unsafe_allow_html=True)
            with col2:
                if 'tutorial_steps' in tool:
                    st.markdown("### 🎓 Tutorial Steps")
                    for step in tool['tutorial_steps']:
                        st.markdown(f"""
                        <div class="tool-card" style="margin: 0.5rem 0; padding: 0.75rem;">
                            <div class="step-indicator" style="display: inline-block; width: 25px; height: 25px; font-size: 0.8rem;">{step['step']}</div>
                            <strong style="color: #8b5cf6;">{step['name']}</strong>
                            <p style="color: var(--text-secondary); margin: 0.3rem 0; font-size: 0.85rem;">{step['description']}</p>
                            <code style="color: #10b981; font-size: 0.75rem;">{step['command']}</code>
                        </div>
                        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📊 Analysis Script Example (GROMACS)")
    st.code(MOLECULAR_DYNAMICS_TOOLS['GROMACS']['analysis_script'], language="python")

# ============================================
# MODULE 4: QSAR & MACHINE LEARNING
# ============================================
elif selected == "4️⃣ QSAR & Machine Learning":
    st.markdown("## 🤖 MODULE 4: QSAR & MACHINE LEARNING TOOLS", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: #d946ef;">🤖 Machine Learning in Drug Discovery</h3>
        <p style="color: var(--text-secondary);">
            <strong>QSAR (Quantitative Structure-Activity Relationship)</strong> models predict biological activity 
            based on molecular descriptors. Combined with ML, these tools accelerate lead optimization by predicting 
            potency, selectivity, and ADMET properties without wet lab experiments.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    tools_data = [
        ("RDKit", QSAR_ML_TOOLS["RDKit"]),
        ("DeepChem", QSAR_ML_TOOLS["DeepChem"]),
        ("Scikit-learn", QSAR_ML_TOOLS["Scikit-learn"]),
    ]
    
    for idx, (name, tool) in enumerate(tools_data):
        with col1 if idx == 0 else (col2 if idx == 1 else col3):
            st.markdown(f"""
            <div class="glass-card" style="height: 100%;">
                <h3 style="color: #d946ef;">{name}</h3>
                <p style="color: var(--text-secondary); font-size: 0.85rem;">{tool['description']}</p>
                <div style="margin: 0.5rem 0;">
                    <span class="info-badge" style="background: linear-gradient(135deg, #6366f1, #d946ef);">{tool['language']}</span>
                </div>
                <h4 style="color: #06b6d4; font-size: 0.85rem;">Key Features:</h4>
                <div style="margin: 0.5rem 0;">
                    {"".join([f'<span class="feature-tag">{f}</span>' for f in tool['key_features']])}
                </div>
                {f"<h4 style='color: #f59e0b; font-size: 0.85rem;'>Fingerprints:</h4><div>{''.join([f'<span class=feature-tag style=background:rgba(245,158,11,0.2)>{k}</span>' for k in tool.get('fingerprint_types', {}).keys()])}</div>" if 'fingerprint_types' in tool else ""}
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📜 Complete Scripts")
    
    for name, tool in QSAR_ML_TOOLS.items():
        with st.expander(f"**{name}** - Full Python Script"):
            st.code(tool['example_script'], language="python")

# ============================================
# MODULE 5: ADMET PREDICTION
# ============================================
elif selected == "5️⃣ ADMET Prediction":
    st.markdown("## 💊 MODULE 5: ADMET PREDICTION TOOLS", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: #10b981;">💊 ADMET - Absorption, Distribution, Metabolism, Excretion, Toxicity</h3>
        <p style="color: var(--text-secondary);">
            ADMET prediction is critical for drug safety and efficacy. Over 50% of drug failures in clinical trials 
            are due to poor pharmacokinetics or toxicity. Computational ADMET prediction helps identify issues early, 
            reducing costly late-stage failures.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    for idx, (name, tool) in enumerate(ADMET_TOOLS.items()):
        with col1 if idx % 2 == 0 else col2:
            st.markdown(f"""
            <div class="glass-card">
                <h3 style="color: #10b981;">{name}</h3>
                <p style="color: var(--text-secondary);">{tool['description']}</p>
                <p style="color: #06b6d4; font-size: 0.85rem;">Access: <a href="{tool['access']}" target="_blank">{tool['access']}</a></p>
                <h4 style="color: #8b5cf6; font-size: 0.85rem;">Key Features:</h4>
                <div style="margin: 0.5rem 0;">
                    {"".join([f'<span class="feature-tag">{f}</span>' for f in tool['key_features']])}
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📜 SwissADME Python Integration Script")
    st.code(ADMET_TOOLS['SwissADME']['python_script'], language="python")

# ============================================
# MODULE 6: RETROSYNTHESIS
# ============================================
elif selected == "6️⃣ Retrosynthesis":
    st.markdown("## 🔄 MODULE 6: RETROSYNTHESIS TOOLS", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: #8b5cf6;">🔄 AI-Powered Retrosynthesis</h3>
        <p style="color: var(--text-secondary);">
            <strong>Retrosynthesis</strong> is the process of working backwards from a target molecule to identify 
            simple starting materials. AI tools like IBM RXN and ASKCos predict synthesis routes, 
            helping chemists plan efficient synthetic pathways.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    for name, tool in RETROSYNTHESIS_TOOLS.items():
        with st.expander(f"**{name}** - {tool['description']}"):
            col1, col2 = st.columns([1, 1])
            with col1:
                st.markdown(f"""
                <div style="margin: 0.5rem 0;">
                    <span class="info-badge" style="background: linear-gradient(135deg, #8b5cf6, #d946ef);">{tool['language']}</span>
                    <span class="info-badge" style="background: linear-gradient(135deg, #06b6d4, #10b981);">{tool['installation'].split(':')[0] if ':' in tool['installation'] else 'pip install'}</span>
                </div>
                <p style="color: var(--text-secondary); font-size: 0.85rem;">{tool['description']}</p>
                <h4 style="color: #f59e0b;">Key Features:</h4>
                <ul style="color: var(--text-secondary);">
                    {"".join([f'<li>{f}</li>' for f in tool['key_features']])}
                </ul>
                """, unsafe_allow_html=True)
            with col2:
                st.markdown("**Example Script:**")
                st.code(tool['example_script'], language="python")
    
    st.markdown("---")
    st.markdown("""
    <div class="glass-card" style="border: 2px solid #10b981;">
        <h3 style="color: #10b981;">🎯 Retrosynthesis Route Format</h3>
        <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; margin-top: 1rem;">
            <div class="metric-box">
                <div style="font-size: 2rem;">📝</div>
                <div class="metric-label">Step</div>
            </div>
            <div class="metric-box">
                <div style="font-size: 2rem;">🌡️</div>
                <div class="metric-label">Conditions</div>
            </div>
            <div class="metric-box">
                <div style="font-size: 2rem;">📊</div>
                <div class="metric-label">Yield</div>
            </div>
            <div class="metric-box">
                <div style="font-size: 2rem;">🎯</div>
                <div class="metric-label">Score</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ============================================
# MODULE 7: VIRTUAL SCREENING
# ============================================
elif selected == "7️⃣ Virtual Screening":
    st.markdown("## 🔍 MODULE 7: VIRTUAL SCREENING TOOLS", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: #f43f5e;">🔍 Virtual Screening</h3>
        <p style="color: var(--text-secondary);">
            Virtual screening searches large compound libraries to identify potential drug candidates 
            that are most likely to bind to a target. It can screen millions of compounds computationally 
            in hours, vs years for experimental HTS.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    for name, tool in VIRTUAL_SCREENING_TOOLS.items():
        with st.expander(f"**{name}** - {tool['description']}"):
            col1, col2 = st.columns([1, 1])
            with col1:
                st.markdown(f"""
                <span class="info-badge" style="background: linear-gradient(135deg, #f43f5e, #d946ef);">{tool['language']}</span>
                <h4 style="color: #10b981; margin-top: 1rem;">Key Features:</h4>
                <ul style="color: var(--text-secondary);">
                    {"".join([f'<li>{f}</li>' for f in tool['key_features']])}
                </ul>
                {f"<h4 style='color: #f59e0b;'>Screening Modes:</h4><ul>{''.join([f'<li><strong>{k}:</strong> {v}</li>' for k,v in tool.get('screening_modes', {}).items()])}</ul>" if 'screening_modes' in tool else ""}
                """, unsafe_allow_html=True)
            with col2:
                st.markdown("**Example Script:**")
                st.code(tool['example_script'], language="python")

# ============================================
# MODULE 8: PROTEIN STRUCTURE
# ============================================
elif selected == "8️⃣ Protein Structure":
    st.markdown("## 🧬 MODULE 8: PROTEIN STRUCTURE PREDICTION", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: #06b6d4;">🧬 AlphaFold2 & Protein Structure Prediction</h3>
        <p style="color: var(--text-secondary);">
            <strong>AlphaFold2</strong> (DeepMind) revolutionized structural biology by accurately predicting 
            protein 3D structures from amino acid sequences. This enables structure-based drug design 
            even when experimental structures are unavailable.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    for name, tool in PROTEIN_STRUCTURE_TOOLS.items():
        with st.expander(f"**{name}** - {tool['description']}"):
            col1, col2 = st.columns([1, 1])
            with col1:
                st.markdown(f"""
                <div style="margin: 0.5rem 0;">
                    <span class="info-badge" style="background: linear-gradient(135deg, #06b6d4, #8b5cf6);">{tool['language']}</span>
                </div>
                <p style="color: var(--text-secondary);">Access: <a href="{tool['access']}" target="_blank">{tool['access']}</a></p>
                <h4 style="color: #10b981;">Key Features:</h4>
                <ul style="color: var(--text-secondary);">
                    {"".join([f'<li>{f}</li>' for f in tool['key_features']])}
                </ul>
                """, unsafe_allow_html=True)
            with col2:
                st.markdown("**Example Script:**")
                st.code(tool['example_script'], language="python")
                if 'interpretation_guide' in tool:
                    st.markdown("**pLDDT Interpretation Guide:**")
                    for range_desc, meaning in tool['interpretation_guide'].items():
                        st.markdown(f"- **{range_desc}:** {meaning}")
    
    st.markdown("---")
    st.markdown("""
    <div class="glass-card" style="border: 2px solid #06b6d4;">
        <h3 style="color: #06b6d4;">🎯 pLDDT Confidence Scores</h3>
        <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; margin-top: 1rem;">
            <div class="metric-box" style="background: rgba(16, 185, 129, 0.2); border-color: #10b981;">
                <div style="color: #10b981; font-weight: 700;">Very High</div>
                <div class="metric-value" style="font-size: 1.5rem; color: #10b981;">>90</div>
                <div class="metric-label">Drug design ready</div>
            </div>
            <div class="metric-box" style="background: rgba(6, 182, 212, 0.2); border-color: #06b6d4;">
                <div style="color: #06b6d4; font-weight: 700;">Confident</div>
                <div class="metric-value" style="font-size: 1.5rem; color: #06b6d4;">70-90</div>
                <div class="metric-label">Good for binding site</div>
            </div>
            <div class="metric-box" style="background: rgba(245, 158, 11, 0.2); border-color: #f59e0b;">
                <div style="color: #f59e0b; font-weight: 700;">Low</div>
                <div class="metric-value" style="font-size: 1.5rem; color: #f59e0b;">50-70</div>
                <div class="metric-label">Disordered regions</div>
            </div>
            <div class="metric-box" style="background: rgba(244, 63, 94, 0.2); border-color: #f43f5e;">
                <div style="color: #f43f5e; font-weight: 700;">Very Low</div>
                <div class="metric-value" style="font-size: 1.5rem; color: #f43f5e;"><50</div>
                <div class="metric-label">Use experimental</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ============================================
# MODULE 9: ANALYSIS & SCRIPTS
# ============================================
elif selected == "9️⃣ Analysis & Scripts":
    st.markdown("## 📊 MODULE 9: ANALYSIS TOOLS & PRACTICAL SCRIPTS", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: #f59e0b;">📊 MD Trajectory Analysis & Practical Scripts Library</h3>
        <p style="color: var(--text-secondary);">
            Ready-to-use Python scripts for molecular dynamics analysis, property calculation, 
            binding site identification, ligand preparation, pharmacophore extraction, and ML toxicity prediction.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    for idx, (name, tool) in enumerate(list(ANALYSIS_TOOLS.items())[:2]):
        with col1 if idx == 0 else col2:
            st.markdown(f"""
            <div class="glass-card">
                <h3 style="color: #f59e0b;">{name}</h3>
                <p style="color: var(--text-secondary);">{tool['description']}</p>
                <div style="margin: 0.5rem 0;">
                    <span class="info-badge" style="background: linear-gradient(135deg, #f59e0b, #ef4444);">{tool['language']}</span>
                </div>
                <h4 style="color: #10b981;">Key Features:</h4>
                <ul style="color: var(--text-secondary);">
                    {"".join([f'<li>{f}</li>' for f in tool['key_features']])}
                </ul>
                <h4 style="color: #8b5cf6;">Example Script:</h4>
                <div class="code-block">{tool['example_script'][:500]}...</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 🛠️ Practical Script Library (50+ Scripts)")
    
    script_names = {
        "1_Molecular_Property_Calculation": "🧪 Molecular Property Calculator",
        "2_Binding_Site_Identification": "🎯 Binding Site Identification",
        "3_Ligand_Preparation": "💊 Ligand Preparation for Docking",
        "4_Pharmacophore_Extraction": "🔮 Pharmacophore Extraction",
        "5_ML_Toxicity_Prediction": "🤖 ML Toxicity Prediction",
    }
    
    for script_key, script_title in script_names.items():
        with st.expander(script_title):
            st.code(PRACTICAL_SCRIPTS[script_key], language="python")

# ============================================
# MODULE 10: TUTORIAL CATALOG
# ============================================
elif selected == "📚 Tutorial Catalog":
    st.markdown("## 📚 COMPLETE TUTORIAL CATALOG", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="glass-card" style="text-align: center;">
        <h2 style="background: var(--accent-gradient); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">🎓 Learning Paths for Students</h2>
        <p style="color: var(--text-secondary);">Choose your level and start learning computational drug discovery tools</p>
    </div>
    """, unsafe_allow_html=True)
    
    tabs = st.tabs(["🌱 Beginner", "⚡ Intermediate", "🚀 Advanced"])
    
    tutorials_by_level = {
        "🌱 Beginner": "beginner",
        "⚡ Intermediate": "intermediate",
        "🚀 Advanced": "advanced"
    }
    
    for tab, (tab_name, level_key) in zip(tabs, tutorials_by_level.items()):
        with tab:
            st.markdown(f"### {tab_name} Level - {len(TUTORIAL_CATALOG[level_key])} Tutorials")
            
            for i, tutorial in enumerate(TUTORIAL_CATALOG[level_key]):
                with st.container():
                    col1, col2 = st.columns([1, 3])
                    with col1:
                        st.markdown(f"""
                        <div class="glass-card" style="text-align: center; height: 100%;">
                            <div class="step-indicator" style="background: {'#10b981' if level_key=='beginner' else '#06b6d4' if level_key=='intermediate' else '#d946ef'};">{i+1}</div>
                            <div style="color: var(--text-muted);">⏱️ {tutorial['duration']}</div>
                        </div>
                        """, unsafe_allow_html=True)
                    with col2:
                        st.markdown(f"""
                        <div class="glass-card">
                            <h3 style="color: #8b5cf6; margin: 0;">{tutorial['title']}</h3>
                            <h4 style="color: #06b6d4; margin: 0.5rem 0;">Skills you'll learn:</h4>
                            <div style="margin: 0.5rem 0;">
                                {"".join([f'<span class="feature-tag">{skill}</span>' for skill in tutorial['skills']])}
                            </div>
                            <div class="progress-container" style="margin-top: 1rem;">
                                <div class="progress-bar" style="width: 0%;"></div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("""
    <div class="glass-card" style="border: 2px solid #6366f1; margin-top: 2rem;">
        <h3 style="color: #6366f1; text-align: center;">🎯 Quick Start Guide</h3>
        <div style="display: grid; grid-template-columns: repeat(5, 1fr); gap: 1rem; margin-top: 1rem;">
            <div class="metric-box">
                <div style="font-size: 2rem;">1️⃣</div>
                <div class="metric-label">Pick a tool</div>
            </div>
            <div class="metric-box">
                <div style="font-size: 2rem;">2️⃣</div>
                <div class="metric-label">Read script</div>
            </div>
            <div class="metric-box">
                <div style="font-size: 2rem;">3️⃣</div>
                <div class="metric-label">Install deps</div>
            </div>
            <div class="metric-box">
                <div style="font-size: 2rem;">4️⃣</div>
                <div class="metric-label">Run demo</div>
            </div>
            <div class="metric-box">
                <div style="font-size: 2rem;">5️⃣</div>
                <div class="metric-label">Apply to project</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div class="footer">
    <p style="font-size: 1.2rem;">🔬 <strong>Computational Drug Discovery Tools Platform</strong></p>
    <p style="font-size: 0.9rem;">50+ Scripts | 9 Modules | Hands-on Learning for Students</p>
    <p style="font-size: 0.75rem; color: #64748b;">
        Tools: RDKit, GROMACS, AutoDock Vina, DeepChem, OpenMM, IBM RXN, ASKCos, AlphaFold2 | 
        For GM sir
    </p>
</div>
""", unsafe_allow_html=True)