import streamlit as st

from alias import normalize_building_name
from research import research_building
from nickname import create_nickname
from logger import save_log

st.set_page_config(
    page_title="建築あだ名メーカー",
    page_icon="🏛️",
    layout="wide"
)

st.title("🏛️ 建築あだ名メーカー")

st.caption(
    "建築作品を人格分析し、特徴やエピソードをもとにあだ名を生成します。（※入力内容は、アプリ改善のため記録されます。個人情報や機密情報は入力しないでください。）"
)

st.markdown("---")

building_name = st.text_input(
    "建築作品名",
    placeholder="例：東大寺南大門、都庁、サヴォア邸"
)

extra_info = st.text_area(
    "追加情報（任意）",
    height=150,
    placeholder="""
例：

所在地
設計者
日本建築学会賞受賞
風と光を活かした研究施設
"""
)

reference_url = st.text_input(
    "参考URL（任意）",
    placeholder="https://example.com"
)

st.markdown("---")

if st.button(
    "人格分析・あだ名生成",
    type="primary"
):

    if not building_name.strip():

        st.warning("建築作品名を入力してください。")

    else:

        official_name = normalize_building_name(
            building_name
        )

        st.success(
            f"正式名称：{official_name}"
        )

        with st.spinner(
            "建築情報を整理中...（少し時間がかかります）"
        ):

            research_text = research_building(
                official_name,
                extra_info,
                reference_url
            )

        st.subheader(
            "📚 建築リサーチ結果"
        )

        st.markdown(
            research_text
        )

        with st.spinner(
            "人格分析中..."
        ):



            nickname_text = create_nickname(
                official_name,
                research_text,
                extra_info
            )


        st.subheader(
            "🎭 建築人格・あだ名"
        )

        st.markdown(
            nickname_text
        )

        save_log(
            building_name=building_name,
            additional_info=extra_info,
            reference_url=reference_url,
            nickname=nickname_text,
            status="success"
        )
