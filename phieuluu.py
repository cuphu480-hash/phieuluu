import os
import random
import base64
import streamlit as st

from database import QUESTIONS
from database_chuong2 import QUESTIONS_CHUONG2
from database_chuong3 import QUESTIONS_CHUONG3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

st.set_page_config(
    page_title="Hành Trình Đến Với Văn Học",
    layout="centered",
    initial_sidebar_state="collapsed"
)


def get_base64_file(file_path):
    if not os.path.isfile(file_path):
        return None
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def normalize_answer(answer):
    return " ".join(str(answer).strip().casefold().split())


if "page" not in st.session_state:
    st.session_state.page = "intro"
if "player" not in st.session_state:
    st.session_state.player = {"xp": 0}

page = st.session_state.page

# =========================================================
# TÙY CHỈNH MÀU SẮC THEO TỪNG CHƯƠNG
# =========================================================
if page == "intro":
    bg_hex, text_hex, card_bg, border_hex = "#FFEFEF", "#4A3E56", "#FFFFFF", "#FFC5C5"
elif page == "chuong1":
    bg_hex, text_hex, card_bg, border_hex = "#172F27", "#344B3A", "#F3EBD7", "#C9A45C"
elif page == "chuong2":
    bg_hex, text_hex, card_bg, border_hex = "#24150E", "#482B19", "#F0DDB9", "#D99B3D"
else:
    bg_hex, text_hex, card_bg, border_hex = "#17121D", "#33252B", "#F2E7D0", "#C69A52"

st.markdown(f"""
<style>
#MainMenu {{visibility: hidden;}}
footer {{visibility: hidden;}}
header {{visibility: hidden;}}
.block-container {{
    padding-top: 1.2rem;
    padding-bottom: 2rem;
    max-width: 850px;
}}
.stApp {{
    background-color: {bg_hex};
}}
.rpg-card {{
    background-color: {card_bg};
    border: 2px solid {border_hex};
    border-radius: 20px;
    padding: 22px;
    color: {text_hex};
    margin-bottom: 15px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
}}
.rpg-header {{
    text-align: center;
    padding: 15px;
    border-radius: 15px;
    margin-bottom: 15px;
    border: 1px solid {border_hex};
}}
div.stButton > button {{
    border-radius: 12px;
    font-weight: bold;
    padding: 0.6rem 1.2rem;
    width: 100%;
    border: 1px solid {border_hex};
}}
</style>
""", unsafe_allow_html=True)

# =========================================================
# MÀN HÌNH INTRO
# =========================================================
if page == "intro":
    st.markdown(
        "<h3 style='text-align: center; color: #4A3E56;'>✨ HÀNH TRÌNH ĐẾN VỚI VĂN HỌC ✨</h3>",
        unsafe_allow_html=True
    )

    video_path = os.path.join(BASE_DIR, "assets", "video", "intro.mp4")
    audio_path = os.path.join(BASE_DIR, "assets", "video", "intro.mp3")

    if os.path.isfile(video_path):
        st.video(video_path, autoplay=True)
    else:
        st.info("Đang tải hành trình...")

    if os.path.isfile(audio_path):
        st.audio(audio_path, autoplay=True)

    col1, col2, col3 = st.columns([2, 1, 2])
    with col3:
        if st.button("BỎ QUA INTRO  →"):
            st.session_state.page = "chuong1"
            st.rerun()

# =========================================================
# CHƯƠNG 1: RỪNG TỪ NGỮ
# =========================================================
elif page == "chuong1":
    if "c1_init" not in st.session_state:
        valid_q = []
        for q in QUESTIONS:
            if isinstance(q, dict) and "question" in q and isinstance(q.get("options"), (list, tuple)):
                ans = q.get("answer")
                if isinstance(ans, str) and ans.strip().upper() in ("A", "B", "C"):
                    ans = ord(ans.strip().upper()) - ord("A")
                if isinstance(ans, int) and 0 <= ans < len(q["options"]):
                    valid_q.append({**q, "answer": ans})
        st.session_state.c1_questions = random.sample(valid_q, min(10, len(valid_q))) if valid_q else []
        st.session_state.c1_dialog_idx = 0
        st.session_state.c1_q_idx = 0
        st.session_state.c1_score = 0
        st.session_state.c1_xp = 0
        st.session_state.c1_streak = 0
        st.session_state.c1_best_streak = 0
        st.session_state.c1_answered = False
        st.session_state.c1_choice = None
        st.session_state.c1_xp_added = False
        st.session_state.c1_init = True

    st.markdown("""
    <div class='rpg-header' style='background-color: #1E4032; color: #F8F0DB;'>
        <div style='color: #E8D39B; font-size: 12px; font-weight: bold;'>THE ENCHANTED FOREST</div>
        <h2 style='margin: 5px 0; color: #F8F0DB;'>RỪNG TỪ NGỮ</h2>
        <div style='color: #C7D5BF; font-size: 13px;'>CHƯƠNG I · HÀNH TRÌNH KHỞI ĐẦU</div>
    </div>
    """, unsafe_allow_html=True)

    dialogues = [
        "Chào mừng bạn đến với Rừng Từ Ngữ!",
        "Một cơn gió bí ẩn đã cuốn mất những con chữ trong Thư viện Tri Thức.",
        "Hãy vượt qua thử thách để thu thập lại những mảnh ghép văn học!"
    ]

    if st.session_state.c1_dialog_idx < len(dialogues):
        idx = st.session_state.c1_dialog_idx
        miu_path = os.path.join(BASE_DIR, "images", "miu.png")
        col_img, col_txt = st.columns([1, 2.5])
        with col_img:
            if os.path.isfile(miu_path):
                st.image(miu_path, width=150)
            else:
                st.markdown("<h1 style='text-align:center;'>🐱</h1>", unsafe_allow_html=True)
            st.markdown(
                "<div style='text-align:center; color:#E8D39B; font-weight:bold;'>MIU - NGƯỜI DẪN ĐƯỜNG</div>",
                unsafe_allow_html=True
            )
        with col_txt:
            st.markdown(f"""
            <div class='rpg-card' style='background-color: #FFF9EB;'>
                <div style='color: #C9A45C; font-weight: bold; font-size: 13px;'>✦ LỜI NHẮN TỪ MIU ({idx+1}/{len(dialogues)}) ✦</div>
                <p style='font-size: 19px; font-weight: bold; margin-top: 15px;'>{dialogues[idx]}</p>
            </div>
            """, unsafe_allow_html=True)
            btn_label = "BẮT ĐẦU KHÁM PHÁ  →" if idx == len(dialogues) - 1 else "TIẾP TỤC HÀNH TRÌNH  →"
            if st.button(btn_label):
                st.session_state.c1_dialog_idx += 1
                st.rerun()

    elif st.session_state.c1_q_idx < len(st.session_state.c1_questions):
        q_idx = st.session_state.c1_q_idx
        total = len(st.session_state.c1_questions)
        q = st.session_state.c1_questions[q_idx]

        st.markdown(
            f"<div style='color:#E8D39B; font-weight:bold; text-align:right; margin-bottom:5px;'>"
            f"⭐ {st.session_state.c1_xp} XP &nbsp;|&nbsp; 🏆 {st.session_state.c1_score} ĐIỂM &nbsp;|&nbsp; "
            f"🔥 CHUỖI: {st.session_state.c1_streak}</div>",
            unsafe_allow_html=True
        )
        st.progress(q_idx / total)

        st.markdown(f"""
        <div class='rpg-card' style='background-color: #FFF9EB; text-align: center;'>
            <div style='color: #557D51; font-weight: bold;'>CHALLENGE {q_idx + 1:02d} / {total:02d}</div>
            <h4 style='margin-top: 10px; color: #344B3A;'>{q['question']}</h4>
        </div>
        """, unsafe_allow_html=True)

        letters = ["A", "B", "C"]
        for i, opt in enumerate(q["options"]):
            if st.button(f"{letters[i]}.  {opt}", key=f"c1_opt_{q_idx}_{i}",
                         disabled=st.session_state.c1_answered):
                st.session_state.c1_answered = True
                st.session_state.c1_choice = i
                if i == q["answer"]:
                    st.session_state.c1_score += 10
                    st.session_state.c1_xp += 10
                    st.session_state.c1_streak += 1
                    st.session_state.c1_best_streak = max(
                        st.session_state.c1_best_streak, st.session_state.c1_streak
                    )
                else:
                    st.session_state.c1_streak = 0
                st.rerun()

        if st.session_state.c1_answered:
            if st.session_state.c1_choice == q["answer"]:
                st.success("✦ CHÍNH XÁC! +10 XP")
            else:
                st.error(f"CHƯA CHÍNH XÁC! Đáp án đúng là: {letters[q['answer']]}. {q['options'][q['answer']]}")
            if st.button("TIẾP TỤC  →", key=f"c1_next_{q_idx}"):
                st.session_state.c1_q_idx += 1
                st.session_state.c1_answered = False
                st.session_state.c1_choice = None
                st.rerun()

    else:
        # Chỉ cộng XP một lần, tránh cộng lặp mỗi lần Streamlit chạy lại
        if not st.session_state.c1_xp_added:
            st.session_state.player["xp"] = st.session_state.player.get("xp", 0) + st.session_state.c1_xp
            st.session_state.c1_xp_added = True

        st.markdown(f"""
        <div class='rpg-card' style='background-color: #1E4032; color: #F8F0DB; text-align: center;'>
            <div style='color: #E8D39B; font-weight: bold;'>✦ QUEST COMPLETED ✦</div>
            <h2 style='color: #F8F0DB;'>🏆 CHIẾN THẮNG CHƯƠNG 1!</h2>
            <p>Những con chữ đã trở về với Thư viện Tri Thức.</p>
            <div style='background-color: #F3EBD7; color: #344B3A; padding: 15px; border-radius: 15px; margin: 15px 0;'>
                <b>🏆 ĐIỂM SỐ:</b> {st.session_state.c1_score}/{len(st.session_state.c1_questions)*10} &nbsp;&nbsp;|&nbsp;&nbsp;
                <b>⭐ KINH NGHIỆM:</b> +{st.session_state.c1_xp} XP &nbsp;&nbsp;|&nbsp;&nbsp;
                <b>🔥 CHUỖI TỐT NHẤT:</b> {st.session_state.c1_best_streak}
            </div>
            <div style='color: #E8D39B; font-weight: bold;'>✧ DANH HIỆU: NGƯỜI KHÁM PHÁ RỪNG TỪ NGỮ ✧</div>
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            if st.button("↻ CHƠI LẠI CHƯƠNG 1"):
                # Trừ XP cũ của chương này trước khi chơi lại
                st.session_state.player["xp"] = max(
                    0, st.session_state.player.get("xp", 0) - st.session_state.c1_xp
                )
                del st.session_state["c1_init"]
                st.rerun()
        with col2:
            if st.button("SANG CHƯƠNG 2  →"):
                st.session_state.page = "chuong2"
                st.rerun()

# =========================================================
# CHƯƠNG 2: MẢNH GHÉP CÂU VĂN
# =========================================================
elif page == "chuong2":
    if "c2_init" not in st.session_state:
        st.session_state.c2_idx = 0
        st.session_state.c2_xp = 0
        st.session_state.c2_correct = 0
        st.session_state.c2_streak = 0
        st.session_state.c2_best_streak = 0
        st.session_state.c2_answered = False
        st.session_state.c2_is_right = False
        st.session_state.c2_xp_added = False
        st.session_state.c2_init = True

    st.markdown("""
    <div class='rpg-header' style='background-color: #3A2113; color: #F6E7C8;'>
        <div style='color: #E9B866; font-size: 12px; font-weight: bold;'>THE ROYAL FOREST ARCHIVE</div>
        <h2 style='margin: 5px 0; color: #F6E7C8;'>MẢNH GHÉP CÂU VĂN</h2>
        <div style='color: #D9C3A0; font-size: 13px;'>✦ CHƯƠNG II ✦</div>
    </div>
    """, unsafe_allow_html=True)

    total = len(QUESTIONS_CHUONG2)

    if total == 0:
        st.warning("Chưa có dữ liệu câu hỏi trong database_chuong2.py")

    elif st.session_state.c2_idx < total:
        idx = st.session_state.c2_idx
        q = QUESTIONS_CHUONG2[idx]

        st.markdown(
            f"<div style='color:#E9B866; font-weight:bold; text-align:right; margin-bottom:5px;'>"
            f"✦ {st.session_state.c2_xp} XP &nbsp;|&nbsp; 📚 {st.session_state.c2_correct}/{total} ĐÚNG "
            f"&nbsp;|&nbsp; 🔥 CHUỖI: {st.session_state.c2_streak}</div>",
            unsafe_allow_html=True
        )
        st.progress(idx / total)

        st.markdown(f"""
        <div class='rpg-card' style='text-align: center;'>
            <div style='color: #A8681B; font-weight: bold;'>CÂU HỎI {idx + 1:02d} / {total:02d}</div>
            <h4 style='margin-top: 10px;'>{q['question']}</h4>
        </div>
        """, unsafe_allow_html=True)

        user_ans = st.text_input(
            "NHẬP TỪ KHÓA CÒN THIẾU:",
            key=f"c2_input_{idx}",
            disabled=st.session_state.c2_answered
        )

        if not st.session_state.c2_answered:
            if st.button("✦ KIỂM TRA ĐÁP ÁN", key=f"c2_check_{idx}"):
                if not normalize_answer(user_ans):
                    st.warning("⚠ Bạn chưa nhập từ khóa!")
                else:
                    st.session_state.c2_answered = True
                    if normalize_answer(user_ans) == normalize_answer(q["answer"]):
                        st.session_state.c2_is_right = True
                        st.session_state.c2_xp += 10
                        st.session_state.c2_correct += 1
                        st.session_state.c2_streak += 1
                        st.session_state.c2_best_streak = max(
                            st.session_state.c2_best_streak, st.session_state.c2_streak
                        )
                    else:
                        st.session_state.c2_is_right = False
                        st.session_state.c2_streak = 0
                    st.rerun()
        else:
            if st.session_state.c2_is_right:
                st.success("✦ CHÍNH XÁC! +10 XP — Tuyệt vời! Một mảnh tri thức đã trở về!")
            else:
                hint = q.get("hint", "Hãy thử suy nghĩ lại nhé!")
                st.error(f"✧ CHƯA CHÍNH XÁC ✧ | Đáp án: {q['answer']} | Gợi ý: {hint}")

            next_label = "HOÀN THÀNH  ✓" if idx == total - 1 else "CÂU TIẾP THEO  ➜"
            if st.button(next_label, key=f"c2_next_{idx}"):
                st.session_state.c2_idx += 1
                st.session_state.c2_answered = False
                st.rerun()

    else:
        if not st.session_state.c2_xp_added:
            st.session_state.player["xp"] = st.session_state.player.get("xp", 0) + st.session_state.c2_xp
            st.session_state.c2_xp_added = True

        st.markdown(f"""
        <div class='rpg-card' style='background-color: #3A2113; color: #F6E7C8; text-align: center;'>
            <div style='color: #E9B866; font-weight: bold;'>THE ROYAL FOREST ARCHIVE</div>
            <h2 style='color: #F6E7C8;'>🏆 HÀNH TRÌNH HOÀN TẤT!</h2>
            <div style='background-color: #F0DDB9; color: #482B19; padding: 15px; border-radius: 15px; margin: 15px 0;'>
                <b>📚 SỐ CÂU ĐÚNG:</b> {st.session_state.c2_correct}/{total} &nbsp;&nbsp;|&nbsp;&nbsp;
                <b>⭐ KINH NGHIỆM:</b> +{st.session_state.c2_xp} XP &nbsp;&nbsp;|&nbsp;&nbsp;
                <b>🔥 CHUỖI TỐT NHẤT:</b> {st.session_state.c2_best_streak}
            </div>
            <div style='color: #E9B866; font-weight: bold;'>✦ HUY HIỆU: "THỢ SĂN TỪ KHÓA" ✦</div>
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            if st.button("↻ CHƠI LẠI CHƯƠNG 2"):
                st.session_state.player["xp"] = max(
                    0, st.session_state.player.get("xp", 0) - st.session_state.c2_xp
                )
                del st.session_state["c2_init"]
                st.rerun()
        with col2:
            if st.button("TIẾP TỤC CHƯƠNG 3  ➜"):
                st.session_state.page = "chuong3"
                st.rerun()

# =========================================================
# CHƯƠNG 3: THƯ VIỆN TRI THỨC (BOSS BATTLE)
# =========================================================
elif page == "chuong3":
    if "c3_init" not in st.session_state:
        valid_q3 = [
            q for q in QUESTIONS_CHUONG3
            if isinstance(q, dict) and isinstance(q.get("statement"), str)
            and isinstance(q.get("answer"), bool) and isinstance(q.get("explain"), str)
        ]
        st.session_state.c3_questions = random.sample(valid_q3, min(10, len(valid_q3))) if valid_q3 else []
        st.session_state.c3_dialog_idx = 0
        st.session_state.c3_idx = 0
        st.session_state.c3_score = 0
        st.session_state.c3_xp = 0
        st.session_state.c3_player_hp = 100
        st.session_state.c3_boss_hp = 100
        st.session_state.c3_answered = False
        st.session_state.c3_last_msg = ""
        st.session_state.c3_last_ok = True
        st.session_state.c3_xp_added = False
        st.session_state.c3_init = True

    st.markdown("""
    <div class='rpg-header' style='background-color: #2A1E36; color: #F2E7D0;'>
        <div style='color: #D9B26A; font-size: 12px; font-weight: bold;'>✦ THE FINAL CHAPTER · CHAPTER III ✦</div>
        <h2 style='margin: 5px 0; color: #F2E7D0;'>THƯ VIỆN TRI THỨC</h2>
        <div style='color: #BFB2CF; font-size: 13px;'>THE FORGOTTEN LIBRARY</div>
    </div>
    """, unsafe_allow_html=True)

    dialogs3 = [
        "Miu Văn Học: Cuối cùng... chúng ta cũng đã đến Thư Viện Tri Thức.",
        "Những giá sách từng chứa hàng ngàn câu chuyện giờ chỉ còn là những trang giấy trắng...",
        "VUA LÃNG QUÊN: Ha ha ha... Đến rồi sao, những kẻ yếu đuối?",
        "VUA LÃNG QUÊN: Ta đã xóa sạch ký ức của biết bao cuốn sách. Chẳng còn ai nhớ được văn học nữa.",
        "Miu Văn Học: Không! Tri thức sẽ không biến mất nếu vẫn còn người gìn giữ.",
        "VUA LÃNG QUÊN: Vậy hãy đánh bại ta bằng chính tri thức của ngươi!",
        "Miu Văn Học: Mình tin bạn! Hãy cùng chiến đấu nào!",
        "⚔ TRẬN CHIẾN CUỐI CÙNG BẮT ĐẦU!"
    ]

    total = len(st.session_state.c3_questions)

    def answer_c3(choice, q):
        """Xử lý khi người chơi chọn ĐÚNG (True) hoặc SAI (False)."""
        st.session_state.c3_answered = True
        if q["answer"] is choice:
            dmg = q.get("damage", 10) if isinstance(q.get("damage"), (int, float)) else 10
            st.session_state.c3_boss_hp = max(0, st.session_state.c3_boss_hp - dmg)
            st.session_state.c3_score += 10
            st.session_state.c3_xp += 10
            st.session_state.c3_last_ok = True
            st.session_state.c3_last_msg = (
                f"✦ PHẢN BIỆN THÀNH CÔNG ✦ Gây {dmg} sát thương!\n\n{q['explain']}"
            )
        else:
            st.session_state.c3_player_hp = max(0, st.session_state.c3_player_hp - 10)
            st.session_state.c3_last_ok = False
            st.session_state.c3_last_msg = f"✧ PHẢN BIỆN THẤT BẠI ✧ -10 HP\n\n{q['explain']}"

    if total == 0:
        st.warning("Chưa có câu hỏi hợp lệ trong database_chuong3.py")

    elif st.session_state.c3_dialog_idx < len(dialogs3):
        d_idx = st.session_state.c3_dialog_idx
        st.markdown(f"""
        <div class='rpg-card' style='background-color: #F2E7D0;'>
            <div style='color: #8A6A2F; font-weight: bold; font-size: 13px;'>✧ CHRONICLES ({d_idx+1}/{len(dialogs3)}) ✧</div>
            <p style='font-size: 18px; font-weight: bold; margin-top: 15px;'>{dialogs3[d_idx]}</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("TIẾP TỤC  →", key=f"c3_dlg_{d_idx}"):
            st.session_state.c3_dialog_idx += 1
            st.rerun()

    elif (st.session_state.c3_player_hp > 0
          and st.session_state.c3_boss_hp > 0
          and st.session_state.c3_idx < total):
        idx = st.session_state.c3_idx
        q = st.session_state.c3_questions[idx]

        col_p, col_vs, col_b = st.columns([2, 1, 2])
        with col_p:
            miu_p = os.path.join(BASE_DIR, "images", "miu.png")
            if os.path.isfile(miu_p):
                st.image(miu_p, width=90)
            st.markdown(
                f"<div style='color:#F2E7D0; font-weight:bold; font-size:13px;'>"
                f"MIU VĂN HỌC ({st.session_state.c3_player_hp}/100 HP)</div>",
                unsafe_allow_html=True
            )
            st.progress(st.session_state.c3_player_hp / 100)
        with col_vs:
            st.markdown(
                "<h2 style='text-align:center; color:#D9B26A; margin-top:30px;'>VS</h2>",
                unsafe_allow_html=True
            )
        with col_b:
            boss_p = os.path.join(BASE_DIR, "images", "boss.png")
            if os.path.isfile(boss_p):
                st.image(boss_p, width=90)
            st.markdown(
                f"<div style='color:#F2E7D0; font-weight:bold; font-size:13px;'>"
                f"VUA LÃNG QUÊN ({st.session_state.c3_boss_hp}/100 HP)</div>",
                unsafe_allow_html=True
            )
            st.progress(st.session_state.c3_boss_hp / 100)

        st.markdown(f"""
        <div class='rpg-card' style='text-align: center;'>
            <div style='color: #8A6A2F; font-weight: bold;'>✦ CÂU {idx + 1:02d}/{total} &nbsp;•&nbsp; ĐIỂM {st.session_state.c3_score} &nbsp;•&nbsp; {st.session_state.c3_xp} XP ✦</div>
            <h4 style='margin-top: 10px;'>{q['statement']}</h4>
        </div>
        """, unsafe_allow_html=True)

        if not st.session_state.c3_answered:
            c1, c2 = st.columns(2)
            with c1:
                if st.button("✓  ĐÚNG", key=f"c3_true_{idx}"):
                    answer_c3(True, q)
                    st.rerun()
            with c2:
                if st.button("✕  SAI", key=f"c3_false_{idx}"):
                    answer_c3(False, q)
                    st.rerun()
        else:
            if st.session_state.c3_last_ok:
                st.success(st.session_state.c3_last_msg)
            else:
                st.error(st.session_state.c3_last_msg)
            if st.button("TIẾP TỤC  →", key=f"c3_next_{idx}"):
                st.session_state.c3_idx += 1
                st.session_state.c3_answered = False
                st.rerun()

    else:
        victory = st.session_state.c3_boss_hp <= 0

        if victory:
            if not st.session_state.c3_xp_added:
                st.session_state.player["xp"] = st.session_state.player.get("xp", 0) + st.session_state.c3_xp
                st.session_state.c3_xp_added = True
            title_res = "♛ VUA LÃNG QUÊN ĐÃ BỊ ĐÁNH BẠI"
            desc_res = "Thư Viện Tri Thức đã được khôi phục. Miu Văn Học cảm ơn người bảo vệ tri thức!"
            badge_res = '✦ DANH HIỆU: "NGƯỜI BẢO VỆ THƯ VIỆN" ✦'
        else:
            title_res = "✧ THƯ VIỆN VẪN CÒN BÓNG TỐI"
            desc_res = "Vua Lãng Quên vẫn chưa bị đánh bại. Hãy rèn luyện tri thức và quay trở lại!"
            badge_res = "HÃY QUAY TRỞ LẠI VÀ VIẾT TIẾP HUYỀN THOẠI"

        st.markdown(f"""
        <div class='rpg-card' style='background-color: #2A1E36; color: #F2E7D0; text-align: center;'>
            <div style='color: #D9B26A; font-weight: bold;'>✧ THE FORGOTTEN LIBRARY ✧</div>
            <h2 style='color: #F2E7D0;'>{title_res}</h2>
            <p>{desc_res}</p>
            <div style='background-color: #F2E7D0; color: #33252B; padding: 15px; border-radius: 15px; margin: 15px 0;'>
                <b>✦ ĐIỂM SỐ:</b> {st.session_state.c3_score} &nbsp;&nbsp;|&nbsp;&nbsp;
                <b>❖ TỔNG KINH NGHIỆM:</b> {st.session_state.player.get('xp', 0)} XP &nbsp;&nbsp;|&nbsp;&nbsp;
                <b>♥ HP CÒN LẠI:</b> {st.session_state.c3_player_hp}
            </div>
            <div style='color: #D9B26A; font-weight: bold;'>{badge_res}</div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("↻ CHƠI LẠI TỪ ĐẦU"):
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.rerun()