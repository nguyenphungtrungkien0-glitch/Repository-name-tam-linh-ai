import streamlit as st
from datetime import date
from calculator import analyze

st.set_page_config(page_title='Tâm Linh AI', page_icon='🔮', layout='wide')

st.title('🔮 TÂM LINH AI')
st.caption('Thần số học • Ngày cá nhân • Can Chi / Ngũ hành • Màu • Số • Giờ • Nên / Không nên')

with st.sidebar:
    st.header('Thông tin cá nhân')
    name = st.text_input('Họ tên', 'Nguyễn Văn A')
    gender = st.selectbox('Giới tính', ['Nam', 'Nữ', 'Khác'])
    dob = st.date_input('Ngày sinh', date(1995, 8, 15), min_value=date(1900,1,1), max_value=date.today())
    birth_time = st.text_input('Giờ sinh', '08:30')
    birth_place = st.text_input('Nơi sinh', 'Hà Nội')
    target = st.date_input('Ngày muốn xem', date.today())
    scenario = st.selectbox('Mục đích', ['Tổng quan', 'Công việc', 'Ký hợp đồng', 'Tài chính', 'Tình cảm', 'Mua xe', 'Nhà cửa'])
    run = st.button('🔮 PHÂN TÍCH NGAY', use_container_width=True)

if run or 'result' not in st.session_state:
    st.session_state.result = analyze(name, dob, gender, birth_time, target, scenario, birth_place)

r = st.session_state.result

c1, c2, c3, c4 = st.columns(4)
c1.metric('Điểm ngày', f"{r['score']}/100")
c2.metric('Đường đời', r['life_path'])
c3.metric('Ngày cá nhân', r['personal_day'])
c4.metric('Năm cá nhân', r['personal_year'])

st.divider()

left, right = st.columns(2)
with left:
    st.subheader('🧮 Kết quả tính toán')
    st.write(f"**Ngày sinh:** {r['dob']}  |  **Giờ:** {r['birth_time']}")
    st.write(f"**Can Chi năm sinh:** {r['can']} {r['chi']}")
    st.write(f"**Ngũ hành nạp âm:** {r['element']}")
    st.write(f"**Can Chi ngày:** {r['day_can']} {r['day_chi']}")
    st.write(f"**Đường đời:** {r['life_path']} — {r['life_path_meaning']}")
    st.write(f"**Tháng cá nhân:** {r['personal_month']}  |  **Ngày cá nhân:** {r['personal_day']}")

with right:
    st.subheader('🎨 Màu & 🔢 Số')
    st.success('**Màu nên ưu tiên:** ' + ' • '.join(r['good_colors']))
    st.warning('**Màu nên hạn chế:** ' + ' • '.join(r['bad_colors']))
    st.info('**Số tham khảo:** ' + ' • '.join(map(str, r['numbers'])))

st.divider()

c1, c2 = st.columns(2)
with c1:
    st.subheader('⏰ Khung giờ tham khảo')
    st.write('**Ưu tiên:**', r['good_hours'])
    st.write('**Hạn chế:**', r['avoid_hours'])
with c2:
    st.subheader('📌 Theo mục đích: ' + r['scenario'])
    st.write('**Nên**')
    for x in r['do']:
        st.write('✅ ' + x)
    st.write('**Không nên**')
    for x in r['avoid']:
        st.write('⚠️ ' + x)

st.divider()
st.subheader('🤖 AI diễn giải')
st.write(
    f"Ngày **{r['target']}** cho mục đích **{r['scenario']}** có điểm tham khảo **{r['score']}/100**. "
    f"Đường đời {r['life_path']} thiên về {r['life_path_meaning'].lower()}. "
    f"Ngày cá nhân {r['personal_day']} là chỉ báo trọng tâm của ngày trong bộ quy tắc thần số học đang dùng. "
    f"Nhóm màu ưu tiên hiện tại là **{', '.join(r['good_colors'])}**, còn nhóm nên hạn chế là **{', '.join(r['bad_colors'])}**. "
    f"Với mục tiêu này, hãy ưu tiên các hành động: {', '.join(r['do'])}."
)
st.caption(r['disclaimer'])
