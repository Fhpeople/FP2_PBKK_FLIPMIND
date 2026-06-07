import streamlit as st
import requests

def render_flashcards_page(BASE_URL, cards_list):
    @st.dialog("➕ Tambah Flashcard Baru")
    def add_dialog():
        st.markdown('<p style="font-size:14px;color:#8A7F72;margin-top:-8px;margin-bottom:16px;">Masukkan istilah baru beserta definisinya untuk ditambahkan ke koleksimu.</p>', unsafe_allow_html=True)
        new_term = st.text_input("Nama Istilah", placeholder="Contoh: React")
        new_def = st.text_area("Deskripsi Definisi Lengkap", placeholder="Tulis definisi di sini...")
        if st.button("Simpan Flashcard", use_container_width=True, type="primary"):
            if new_term.strip() and new_def.strip():
                requests.post(f"{BASE_URL}/flashcards", json={"id": 0, "term": new_term.strip(), "definition": new_def.strip()})
                st.rerun()
            else: 
                st.warning("Mohon isi seluruh data.")

    @st.dialog("✏️ Edit Flashcard")
    def edit_dialog(card):
        st.markdown('<p style="font-size:14px;color:#8A7F72;margin-top:-8px;margin-bottom:16px;">Ubah nama istilah atau isi deskripsi definisi dari kartu ini.</p>', unsafe_allow_html=True)
        e_term = st.text_input("Ubah Nama Istilah", value=card['term'])
        e_def = st.text_area("Ubah Definisi", value=card['definition'])
        if st.button("Perbarui Data", use_container_width=True, type="primary"):
            if e_term.strip() and e_def.strip():
                requests.put(f"{BASE_URL}/flashcards/{card['id']}", json={"id": card['id'], "term": e_term.strip(), "definition": e_def.strip()})
                st.rerun()
            else: 
                st.warning("Data tidak boleh kosong.")

    @st.dialog("⚠️ Konfirmasi Hapus")
    def del_dialog(card):
        st.warning(f"Apakah kamu yakin ingin menghapus kartu '**{card['term']}**'?")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("Ya, Hapus", use_container_width=True, type="primary"):
                requests.delete(f"{BASE_URL}/flashcards/{card['id']}")
                st.rerun()
        with c2:
            if st.button("Batal", use_container_width=True): 
                st.rerun()

    @st.dialog("🧠 Cek Pemahaman")
    def check_dialog(card):
        st.markdown(f"""
        <p style="font-size:14px;color:#8A7F72;margin-top:-8px;margin-bottom:16px;">Jelaskan definisi dari istilah berikut berdasarkan pemahamanmu sendiri.</p>
        <div style="border-radius:14px;background:#EFE9F5;border:1px solid #E2D9CC;padding:16px;margin-bottom:16px;">
            <p style="font-size:11px;color:#6D28D9;font-weight:700;text-transform:uppercase;letter-spacing:0.08em;margin:0 0 4px;">Istilah</p>
            <p style="font-size:24px;font-weight:800;color:#1A1612;margin:0;">{card['term']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        user_ans = st.text_area("Jawaban kamu:", placeholder="Tuliskan definisi berdasarkan pemahamanmu...", height=110)
        
        if st.button("🚀 Periksa & Evaluasi", use_container_width=True, type="primary"):
            if user_ans.strip():
                r = requests.post(f"{BASE_URL}/flashcards/{card['id']}/check", json={"user_answer": user_ans.strip()})
                if r.ok:
                    st.session_state[f"fb_{card['id']}"] = r.json()
                    st.session_state[f"show_res_popup_{card['id']}"] = True
                    st.rerun()
            else: 
                st.warning("Tulis jawabanmu dulu.")

    @st.dialog("📊 Hasil Penilaian Akurasi")
    def result_dialog(card):
        res = st.session_state.get(f"fb_{card['id']}")
        if res:
            score = res["score"]
            status = res["status"]
            b_color, bg, border, tc = ("#3CAF5E", "#dff0e3", "#b2dcb9", "#1e532b") if status == "Sesuai" else ("#E8A045", "#fdf3e7", "#f5dfc2", "#704815") if status == "Cukup" else ("#E84545", "#fdeceb", "#f7c7c4", "#7a1a16")
                
            st.markdown(f"""
            <div style="border-radius:14px; background:{bg}; border:1px solid {border}; padding:16px; margin-bottom:20px;">
                <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:12px;">
                    <span style="font-weight:800; font-size:18px; color:{tc};">{status}</span>
                    <span style="font-family:'Sora',sans-serif; font-weight:800; font-size:24px; color:{tc};">{score}%</span>
                </div>
                <div class="fm-score-bar-wrap" style="background:#e5e7eb;"><div class="fm-score-bar" style="width:{score}%; background:{b_color};"></div></div>
                <p style="font-size:14px; color:{tc}; margin-top:8px; font-weight:500;">{res['message']}</p>
            </div>
            <p style="font-size:11px; color:#8A7F72; font-weight:700; text-transform:uppercase; letter-spacing:0.08em; margin-bottom:6px;">Definisi yang Benar:</p>
            <div class="fm-def-box" style="margin-top:0px;">
                <div style="font-size:0.88rem; color:#1A1612; font-weight:500;">{card['definition']}</div>
            </div>
            """, unsafe_allow_html=True)
        
        if st.button("Selesai & Tutup", use_container_width=True):
            st.session_state.pop(f"fb_{card['id']}", None)
            st.session_state.pop(f"show_res_popup_{card['id']}", None)
            st.rerun()

    for card in cards_list:
        if st.session_state.get(f"show_res_popup_{card['id']}"):
            result_dialog(card)

    head_col1, head_col2 = st.columns([4, 1.2])
    with head_col1:
        st.markdown('<div class="fm-section" style="margin-top: 8px;">📂 Koleksi Flashcard</div>', unsafe_allow_html=True)
    with head_col2:
        if st.button("＋ Tambah Flashcard", use_container_width=True, type="primary"): 
            add_dialog()

    st.write("")

    if not cards_list:
        st.info("Belum ada kartu belajar. Silakan klik tombol '＋ Tambah Flashcard' untuk memasukkan data pertama!")
    else:
        cols = st.columns(3, gap="medium")
        for idx, card in enumerate(cards_list):
            with cols[idx % 3]:
                if f"flip_{card['id']}" not in st.session_state: 
                    st.session_state[f"flip_{card['id']}"] = False
                is_flipped = st.session_state[f"flip_{card['id']}"]
                flipped_class = "is-flipped" if is_flipped else ""

                card_html = f"""
                <div class="fm-flip-scene">
                    <div class="fm-flip-inner {flipped_class}">
                        <div class="fm-flip-front">
                            <div class="fm-fm-content">
                                <div class="fm-card-term">{card['term']}</div>
                            </div>
                            <div class="flex justify-between items-center w-full">
                                <span class="fm-card-badge">#{card['id']}</span>
                            </div>
                        </div>
                        <div class="fm-flip-back">
                            <div>
                                <div class="fm-back-term">{card['term']}</div>
                                <div class="fm-back-def">{card['definition']}</div>
                            </div>
                            <span style="font-size:0.68rem;color:#8A7F72;font-weight:600;text-transform:uppercase;">📖 Definisi</span>
                        </div>
                    </div>
                </div>
                """
                st.markdown(card_html, unsafe_allow_html=True)

                b1, b2, b3, b4 = st.columns(4, gap="small")
                with b1:
                    if st.button("👁️", key=f"view_{card['id']}", help="Tutup Definisi" if is_flipped else "Lihat Definisi", use_container_width=True):
                        st.session_state[f"flip_{card['id']}"] = not st.session_state[f"flip_{card['id']}"]
                        st.rerun()
                with b2:
                    if st.button("✍️", key=f"test_{card['id']}", help="Cek Pemahaman", use_container_width=True):
                        st.session_state[f"flip_{card['id']}"] = False
                        check_dialog(card)
                with b3:
                    if st.button("📝", key=f"edit_{card['id']}", help="Edit Kartu", use_container_width=True): 
                        edit_dialog(card)
                with b4:
                    if st.button("🗑️", key=f"del_{card['id']}", help="Hapus Kartu", use_container_width=True): 
                        del_dialog(card)