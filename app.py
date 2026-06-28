import streamlit as st
import time

st.set_page_config(
    page_title="HELLO CHÚ QUÝ!!",
    page_icon="❤️",
)

# =========================
# Session State
# =========================
if "page" not in st.session_state:
    st.session_state.page = 0

# =========================
# PAGE 0
# =========================

if st.session_state.page == 0:

    st.title("HELLO CHÚ QUÝ!!")

    st.write("")

    st.markdown("""
# ⚠️ Hệ thống phát hiện một người đẹp trai (chắc thế) đang truy cập.

Muốn gặp chủ nhân của trang web...

👉 Anh phải vượt qua **3 thử thách**.

Có chắc chắn muốn tiếp tục không? 😏
""")

    if st.button("Bắt đầu"):
        st.session_state.page = 1
        st.rerun()

# =========================
# PAGE 1
# =========================

elif st.session_state.page == 1:

    st.header("Level 1")

    st.subheader("Anh có nhớ em Nhung không? 🥺")

    answer = st.radio(
        "",
        (
            "🙄 Không",
            "🤔 Bình thường",
            "🥹 Nhớ muốn chết"
        )
    )

    if st.button("Xác nhận"):

        if answer == "🙄 Không":
            st.error("❌ Sai rồi.\n\nHệ thống nghi ngờ anh trả lời tào lao và khùng điên 😡")

        elif answer == "🤔 Bình thường":
            st.warning("🤨 Bình thường hả? Có cl ấy\n\nChọn lại đê.")

        else:
            st.success("✅ĐM giờ mới trả lời đúng????, phải đến lần thứ 3 anh mới chọn cái này hả??????")
            time.sleep(5)
            st.session_state.page = 2
            st.rerun()

# =========================
# PAGE 2
# =========================

elif st.session_state.page == 2:

    st.header("Level 2")

    mood = st.selectbox(
        "Hôm nay anh thấy thế nào?",
        (
            "😊 Vui",
            "😴 Mệt",
            "😔 Buồn",
            "🥹 Nhớ em (anh phải chọn cái này)"
        )
    )

    if st.button("Tiếp tục ❤️"):

        if mood == "😊 Vui":
            st.success("Ok vui rồi, tày ròi tại sao không chọn nhớ em đm 🥰")

        elif mood == "😴 Mệt":
            st.info("🤍 Đi chơi vui bỏ mịa, mệt tđn được. Mệt thì ôm bà cái nh. NHƯNG tại sao không chọn nhớ em đm")

        elif mood == "😔 Buồn":
            st.warning("Hâhhahahhaahhaaha.\n\nXa con này 1 tí là lại buồn ngay. NHƯNG tại sao không chọn nhớ em đm ❤️")

        else:
            st.success("🥹 Ỏ thanks, nhưng em hok nhớ anh lew lew")

        time.sleep(5)

        st.session_state.page = 3
        st.rerun()

# =========================
# PAGE 3
# =========================

elif st.session_state.page == 3:

    st.header("Last question 😎")

    st.subheader("Em Nhung có xinh đẹp tuyệt vời không?")

    beauty = st.radio(
        "",
        (
            "🙄 Không",
            "🙂 Cũng được",
            "👑 Đẹp nhất thế giới"
        )
    )

    if st.button("Trả lời"):

        if beauty == "🙄 Không":
            st.error("🚨 ??? KHÔNG LÀ KHÔNG TĐN NÀO.\n\nCon mắt này nhìn người -100 điểm 😡")

        elif beauty == "🙂 Cũng được":
            st.warning("🙂 Anh còn một cơ hội cuối cùng, chọn cho nó hẳn hoi???")

        else:
            st.success("🥰 Bộ khen em xinh khó lắm hả?? Giận rồi, yêu cầu mua 1 ly trà sữa để em Nhung hết giận dm")
            time.sleep(5)
            st.session_state.page = 4
            st.rerun()

# =========================
# PAGE 4
# =========================

elif st.session_state.page == 4:

    st.balloons()

    st.title("🎉 THÔI THÌ CHÚC MỪNG 🎉")

    st.success("Anh đã có cơ hội mua trà sữa cho em Nhung sau khi vượt qua các thử thách diệu kỳ ❤️")

    st.markdown("---")

    st.header("💌 Phần thưởng của anh nhé, sến thì cũng ráng mà đọc đm")

    st.write("""

## Gửi anh...

Chú hok có nghĩa vụ phải đưa đón hay dành thời gian cho em Nhung nhưng chú vẫn làm nên em thấy trân trọng lắm.
             
Em Nhung cảm ơn hihi

1 fact mà sau khi quen nhau em thấy thích ở anh là sự tử tế. Cảm ơn anh đã tử tế với mọi người và với em :3

❤️

I love you pặc pặc

""")

    st.image("love.jpg", width=500)

    st.balloons()

    st.markdown("---")

    if st.button("🤗 Bấm để được nhận quà"):

        st.success("Đã gửi 999 cái ôm ❤️")

    if st.button("💋 Muốn nhận quà nữa không?"):

        progress = st.progress(0)

        for i in range(100):
            time.sleep(0.02)
            progress.progress(i + 1)

        st.success("😘 Quà của anh là mua 1 ly trà sữa cho em Nhung.")

    if st.button("🙈 Đừng bấm vào đây"):

        st.info("🤭 Em biết ngay anh sẽ bấm mà đm.\n\n Đồ ngừi già lew lew")