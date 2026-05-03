import streamlit as st
from datetime import datetime
import time

# إعدادات الصفحة
st.set_page_config(page_title="HBD محما 🎂", page_icon="🤣", layout="centered")

# --- لمسة التصميم الشخصية (CSS) ---
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #FFDEE9 0%, #B5FFFC 100%);
    }
    .main-title {
        font-size: 50px;
        color: #2E4053;
        text-align: center;
        font-family: 'Arial';
        font-weight: bold;
    }
    .custom-box {
        background: rgba(255, 255, 255, 0.5);
        padding: 25px;
        border-radius: 20px;
        border: 2px dashed #FF4B4B;
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

# --- حساب وقت عيد ميلاد محما ---
target_date = datetime(2026, 5, 29, 0, 0, 0)
now = datetime.now()
diff = target_date - now

# --- واجهة الموقع ---
st.markdown('<p class="main-title">هاي محما 🙃🎈</p>', unsafe_allow_html=True)

if diff.total_seconds() > 0:
    # العداد التنازلي
    days = diff.days
    hours, remainder = divmod(diff.seconds, 3600)
    minutes, seconds = divmod(remainder, 60)

    st.markdown(f"""
        <div class="custom-box">
            <h3 style="color: #2E4053;">باقي على يوم ميلادك يا "محما":</h3>
            <h1 style="color: #FF4B4B;">{days} يوم و {hours:02d}:{minutes:02d}:{seconds:02d}</h1>
            <p>خلاص بتصير شايب 😔😂</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.write("")
    with st.chat_message("assistant", avatar="😎"):
        st.write("دلعتك بس لا تتعود 🤓!")

    # تحديث العداد كل ثانية
    time.sleep(1)
    st.rerun()

else:
    # يوم العيد
    st.balloons()
    st.markdown("<h1 style='text-align:center;'>🎊 كل عام وانت بخير وصحة سلامة و كل عام واحنا في حياة بعض 🥰! 🎊</h1>", unsafe_allow_html=True)
    
    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExM2pxZzR3bmZ3bmZ3bmZ3bmZ3bmZ3bmZ3bmZ3bmZ3bmZ3bmZ3JlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/26fpbuLnxXID65bhu/giphy.gif")

    # تقسيم الموقع لتبويبات
    tab1, tab2, tab3 = st.tabs(["رسالة لك 💌", "ذكريات وضحك 📸", "هديتك 🎁"])
    
    with tab1:
        st.subheader("رغم اني كنت زعلانة منك بس تستاهل ❤️..")
        st.write("""
        محما، حبيت أسوي لك شي غريب ومختلف هالسنة.. 
        رغم الزعل اللي صار بس تظل غالي، وما حبيت يمر يوم ميلادك بدون ما أترك بصمة بسيطة. 
        كل عام وأنت أسعد إنسان، وكل عام وأنت "محما" اللي نعرفه (بكل غلسته)! 😂
        """)
        
    with tab2:
        st.subheader("ذكريات ما تنتسى 📸")
        st.write("لو بجلس أكتب المواقف اللي تضحك ما راح نخلص..")
        st.info("تذكر لما كنا نضحك على أشياء تافهة؟ الله يديم الضحكة يا شايب.")
        
    with tab3:
        st.subheader("وين الهدية؟ 🎁")
        st.write("الهدية هي إني برمجت لك موقع كامل، وش تبي أكثر من كذا؟ دلال!")
        if st.button("اضغط هنا لمفاجأة أخيرة"):
            st.snow()
            st.toast("أحبك يا صديقي!")
            st.success("هديتك الحقيقية هي إني رضيت عنك، مبروك! 🎉")

# تذييل الصفحة
st.markdown("---")
st.markdown("<p style='text-align: center;'>صُنع بحب 🙃</p>", unsafe_allow_html=True)
