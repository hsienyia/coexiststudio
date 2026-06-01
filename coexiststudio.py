import streamlit as st

# 網頁基本設定 (需放在最上方)
st.set_page_config(page_title="朝夕相處 婚禮顧問系統", page_icon="🌿", layout="centered")

# --- 網頁標題與前言 ---
st.title("🌿 朝夕相處 coexist studio")
st.subheader("全方位婚禮視覺顧問系統")
st.write("歡迎！我們將透過幾個簡單的問題，為您梳理婚禮所需的佈置細節，並初步估算預算。")
st.divider() # 分隔線

# 建立用來計算的變數
budget_min = 0
budget_max = 0
selected_items = []
recommended_items = []

# --- 【階段一：基本資訊收集】 ---
st.header("【第一階段：基本資訊確認】")
wedding_date = st.date_input("📅 請選擇您的預計婚期：")

venue_list = [
    "桃園 - 皇家薇庭 Royal Wedding", "桃園 - 南方莊園渡假飯店", "桃園 - 青青格麗絲莊園 / 風車莊園",
    "桃園 - 古華花園飯店", "桃園 - COZZI Blu 和逸飯店", "桃園 - 彭園婚宴會館 (八德館/桃園館)",
    "桃園 - 晶宴會館 (桃園館/中壢館)", "桃園 - 桃園喜來登酒店", "桃園 - 尊爵大飯店", "桃園 - 鉑宴婚宴會館",
    "台北 - 翡麗詩莊園 Chateau de Felicite", "台北 - 台北萬豪酒店 Taipei Marriott", "台北 - 台北文華東方酒店 Mandarin Oriental",
    "台北 - 台北晶華酒店 Regent Taipei", "台北 - 台北君悅酒店 Grand Hyatt", "台北 - 台北遠東香格里拉 Shangri-La",
    "台北 - 大直典華 DENWELL", "台北 - 台北W飯店 W Taipei", "台北 - 台北寒舍艾美酒店 Le Méridien", "台北 - 圓山大飯店 The Grand Hotel",
    "其他 (自行輸入)"
]

venue_choice = st.selectbox("🏰 請選擇您的宴客場地：", venue_list)
# 如果選擇其他，則跳出文字輸入框
if venue_choice == "其他 (自行輸入)":
    wedding_venue = st.text_input("請輸入您的宴客場地名稱：")
else:
    wedding_venue = venue_choice
st.divider()

# --- 【階段二：視覺風格定調】 ---
st.header("【第二階段：尋找您的命定風格】")
style_options = [
    "1. 現代侘寂風 (留白、線條感、高彩度點綴)",
    "2. 法式自然散策 (花叢感、碎花、自然蔓延)",
    "3. 韓系極簡優雅 (乾淨白綠色、對稱、高級感)",
    "4. 前衛時髦撞色 (高飽和對比、視覺衝擊)"
]
style = st.radio("👉 請選擇您最喜歡的風格：", style_options)
st.divider()

# --- 【模組一：核心視覺與合影區】 ---
st.header("【第三階段：核心視覺與合影區】")
if st.checkbox("需要「拍照送客區」(含背板/布幔、大型花柱或拱門) [約 $30,000-$50,000起]"):
    budget_min += 30000; budget_max += 50000; selected_items.append("拍照送客區主視覺")
if st.checkbox("需要小資方案「公版拍照區佈置」 [約 $25,000起]"):
    budget_min += 25000; budget_max += 25000; selected_items.append("公版拍照區佈置")
st.divider()

# --- 【模組二：迎賓與動線指引】 ---
st.header("【第四階段：迎賓與動線指引】")
if st.checkbox("需要「迎賓板或落地迎賓鏡」 [約 $4,000-$4,500起]"):
    budget_min += 4000; budget_max += 5500; selected_items.append("迎賓視覺 (迎賓板/鏡)")
if st.checkbox("需要「相簿桌與收禮桌佈置」 [約 $2,500-$5,000起]"):
    budget_min += 2500; budget_max += 5000; selected_items.append("相簿與收禮桌佈置")
st.divider()

# --- 【模組三：宴客空間與用餐區】 ---
st.header("【第五階段：宴客空間】")
if st.checkbox("需要「主桌花」設計？(大幅提升敬酒特寫質感) [約 $6,000-$9,000]"):
    budget_min += 6000; budget_max += 9000; selected_items.append("高規格主桌花")

tables = st.number_input("需要幾桌「客桌花」佈置？(單價約 $600/桌，若不需要請維持 0)", min_value=0, value=0, step=1)
if tables > 0:
    budget_min += tables * 600; budget_max += tables * 800; selected_items.append(f"客桌花 ({tables}桌)")

if st.checkbox("需要「舞台主體花藝與Logo」？ [約 $8,000-$11,000起]"):
    budget_min += 8000; budget_max += 11000; selected_items.append("舞台視覺佈置")
st.divider()

# --- 【模組四：證婚儀式專區】 ---
st.header("【第六階段：證婚儀式專區】")
if st.checkbox("需要「證婚走道花」或「宴客進場走道花」？ [單座約 $2,500-$6,000起]"):
    budget_min += 15000; budget_max += 30000; selected_items.append("浪漫走道花")
    recommended_items.append("💡 顧問建議：走道花可搭配「走道撒花瓣 ($4,500)」，讓進場畫面更加夢幻。")
st.divider()

# --- 【模組五：個人專屬花禮】 ---
st.header("【第七階段：個人專屬花禮】")
if st.checkbox("需要客製化「新娘鮮花捧花」？(含新郎胸花) [約 $3,000-$5,000起]"):
    budget_min += 3000; budget_max += 5000; selected_items.append("新娘鮮花捧花 (含新郎胸花)")
    
corsage_count = st.number_input("需要多少份「主婚人/招待/伴郎胸花」？(單價 $400，若無請維持 0)", min_value=0, value=0, step=1)
if corsage_count > 0:
    budget_min += corsage_count * 400; budget_max += corsage_count * 400; selected_items.append(f"親友胸花 ({corsage_count}份)")
st.divider()

# --- 【模組六：結算按鈕與報告產出】 ---
# 當使用者點擊這個按鈕時，才會顯示下方結果
if st.button("產生專屬報價單 📋", type="primary"):
    st.header("📋 您的專屬婚禮佈置企劃初步估價")
    st.write(f"**🗓️ 婚期：** {wedding_date}")
    st.write(f"**🏰 場地：** {wedding_venue}")
    
    if len(selected_items) == 0:
        st.warning("您目前尚未選擇任何具體項目，歡迎隨時與我們聯繫討論客製化需求！")
    else:
        st.success("✅ 您選擇的服務項目包含：")
        for item in selected_items:
            st.write(f"- {item}")
            
        st.info(f"### 💰 總預算初步預估區間：\n### NT$ {budget_min:,} ~ NT$ {budget_max:,} 元")
        
        if len(recommended_items) > 0:
            st.write("---")
            st.write("✨ **來自花藝設計師的加分建議：**")
            for rec in recommended_items:
                st.write(f"- {rec}")
                
        st.caption("⚠️ 注意事項：\n1. 此為初步估算，實際報價將依最終花量、花材等級而定。\n2. 表單不包含「跨區車馬費」，桃園/中壢以外地區將依里程另行報價。")
