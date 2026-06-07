import streamlit as st
import pandas as pd

def render_statistics_page(stats_data, total_cards):
    st.markdown("<h2 style='font-family:Sora; font-weight:800; color:#1A1612; margin-bottom:4px;'>📊 Dashboard Progress Belajar</h2>", unsafe_allow_html=True)
    st.write("Analisis data statistik hasil riwayat pengerjaan uji pemahaman kamu secara real-time.")
    st.write("")
    
    total_attempts = stats_data.get('total_attempts', 0)
    history_list = stats_data.get('history', [])
    avg_score = sum(h.get('score', 0) for h in history_list) / len(history_list) if history_list else 0
    
    m1, m2, m3 = st.columns(3, gap="medium")
    with m1:
        st.markdown(f"""<div class="fm-metric-card"><div class="fm-metric-icon" style="background:#EFE9F5; color:#6D28D9;">📁</div><div><div class="fm-metric-label">Total Kartu</div><div class="fm-metric-val">{total_cards}</div></div></div>""", unsafe_allow_html=True)
    with m2:
        st.markdown(f"""<div class="fm-metric-card"><div class="fm-metric-icon" style="background:#FFF3E0; color:#E8A045;">⚡</div><div><div class="fm-metric-label">Total Uji Pemahaman</div><div class="fm-metric-val">{total_attempts}</div></div></div>""", unsafe_allow_html=True)
    with m3:
        st.markdown(f"""<div class="fm-metric-card"><div class="fm-metric-icon" style="background:#E8F5E9; color:#3CAF5E;">🎯</div><div><div class="fm-metric-label">Rata-rata Akurasi</div><div class="fm-metric-val">{int(avg_score)}%</div></div></div>""", unsafe_allow_html=True)

    st.markdown("<hr style='border:none; border-top:1.5px solid #E5E0D8; margin: 18px 0;'>", unsafe_allow_html=True)
    st.markdown("<div style='font-family:Sora; font-weight:600; margin-bottom:15px; color:#1A1612;'>📈 Grafik Akurasi Uji Pemahaman</div>", unsafe_allow_html=True)
    
    if history_list:
        scores = [h.get('score', 0) for h in history_list]
        quiz_attempts = [f"Tes Ke-{i+1}" for i in range(len(scores))]
        df_line = pd.DataFrame({"Urutan Tes": quiz_attempts, "Skor Akurasi (%)": scores}).set_index("Urutan Tes")
        
        st.line_chart(df_line, color="#7c3aed", use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown("""<div style="background-color: #e0f2fe; border-left: 4px solid #0284c7; padding: 14px; border-radius: 8px; font-size: 0.88rem; color: #0369a1;">💡 <strong>Analisis Garis Tren:</strong> Jika garis grafismu bergerak naik ke kanan, pemahaman logikamu berkembang pesat!</div>""", unsafe_allow_html=True)
    else:
        st.markdown("""</div>""", unsafe_allow_html=True)
        st.markdown("""<div class="fm-panel" style="text-align:center; padding: 40px; color:#8A7F72;"><div style="font-size: 2rem; margin-bottom: 10px;">📈</div><strong>Belum ada riwayat tes ditemukan.</strong><br>Silakan uji pemahamanmu terlebih dahulu untuk memunculkan grafiknya!</div>""", unsafe_allow_html=True)