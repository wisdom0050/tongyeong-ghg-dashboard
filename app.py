import hmac
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="통영에코파워 온실가스 배출량 대시보드",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def _get_expected_password() -> str:
    try:
        secret_pw = st.secrets["APP_PASSWORD"]
        if secret_pw:
            return str(secret_pw)
    except Exception:
        pass
    return "1234"


def check_password() -> bool:
    if st.session_state.get("auth_ok"):
        return True

    expected = _get_expected_password()

    st.title("통영에코파워 온실가스 배출량 대시보드")
    st.caption("접근 비밀번호를 입력해야 대시보드가 열립니다.")

    with st.form("password_form", clear_on_submit=False):
        entered = st.text_input("비밀번호", type="password", placeholder="비밀번호 입력")
        submitted = st.form_submit_button("입장", type="primary")

    if submitted:
        if hmac.compare_digest(entered.encode("utf-8"), expected.encode("utf-8")):
            st.session_state["auth_ok"] = True
            st.rerun()
        else:
            st.error("비밀번호가 일치하지 않습니다.")

    return False


if not check_password():
    st.stop()

top_col1, top_col2 = st.columns([9, 1])
with top_col2:
    if st.button("잠금"):
        st.session_state["auth_ok"] = False
        st.rerun()

st.markdown(
    "<style>.block-container { padding-top: 0.5rem; padding-bottom: 0.5rem; }</style>",
    unsafe_allow_html=True,
)

html_path = Path(__file__).parent / "tongyeong_ghg_dashboard_2026_Q3_interactive-v4_2.html"
html_code = html_path.read_text(encoding="utf-8")

components.html(html_code, height=1200, scrolling=True)
