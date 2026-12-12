import streamlit as st



def style_background_home():
    st.markdown("""
        <style>
            .stApp {
                background: #101820 !important;
                color: #f5f0e8 !important;
            }

            .block-container {
                max-width: 1180px !important;
                padding-left: 1.25rem !important;
                padding-right: 1.25rem !important;
                padding-bottom: 3rem !important;
            }

            .stApp div[data-testid="stColumn"] {
                background: transparent !important;
                border: 0 !important;
                border-radius: 0 !important;
                box-shadow: none !important;
                min-height: 0 !important;
                padding: 0 !important;
                transition: none !important;
            }

            .home-intro {
                max-width: 850px;
                margin: 0 auto 2.5rem;
                text-align: center;
            }

            .home-eyebrow,
            .home-card-number {
                color: #79d3c4 !important;
                font-family: 'Outfit', sans-serif;
                font-size: 0.76rem !important;
                font-weight: 700;
                letter-spacing: 0.14rem;
                margin: 0 0 0.65rem !important;
            }

            .home-intro h2 {
                color: #f5f0e8 !important;
                font-family: 'Outfit', sans-serif !important;
                font-size: clamp(2rem, 4vw, 3.2rem) !important;
                line-height: 1.08 !important;
                margin: 0 0 1rem !important;
            }

            .home-intro > p:last-child {
                color: #bfcbcd !important;
                font-family: 'Outfit', sans-serif;
                font-size: 1.08rem;
                line-height: 1.65;
                margin: 0 auto;
                max-width: 740px;
            }

            .home-section-title {
                color: #f5f0e8;
                font-family: 'Outfit', sans-serif;
                font-size: 1.6rem;
                font-weight: 700;
                margin: 2.75rem 0 1rem;
            }

            .home-feature-card,
            .home-step-card,
            .home-portal-card {
                background: #17242c;
                border: 1px solid #31434a;
                border-radius: 1rem;
                height: 100%;
                padding: 1.35rem;
            }

            .home-feature-card {
                min-height: 12.5rem;
            }

            .home-feature-card h3,
            .home-step-card h3 {
                color: #f5f0e8 !important;
                font-family: 'Outfit', sans-serif !important;
                font-size: 1.15rem !important;
                line-height: 1.25 !important;
                margin: 0 0 0.65rem !important;
            }

            .home-feature-card p:last-child,
            .home-step-card p,
            .home-portal-card p:last-child {
                color: #bfcbcd !important;
                font-family: 'Outfit', sans-serif;
                font-size: 0.96rem;
                line-height: 1.55;
                margin: 0;
            }

            .home-feature-card .home-card-number {
                margin-bottom: 0.85rem !important;
            }

            .home-step-card {
                min-height: 11rem;
                padding: 1.1rem;
            }

            .home-step-number {
                align-items: center;
                background: #0d8b83;
                border-radius: 50%;
                color: #ffffff;
                display: inline-flex;
                font-family: 'Outfit', sans-serif;
                font-weight: 700;
                height: 2rem;
                justify-content: center;
                margin-bottom: 0.85rem;
                width: 2rem;
            }

            .home-note {
                color: #aebbbe !important;
                font-family: 'Outfit', sans-serif;
                font-size: 0.9rem;
                line-height: 1.55;
                margin-top: 0.9rem;
            }

            .home-portal-card {
                background: linear-gradient(145deg, #fff0ed 0%, #f5c4bc 100%);
                border: 1px solid #df6b5d;
                border-radius: 1.25rem;
                min-height: 14rem;
                margin-bottom: 0.9rem;
                padding: 1.5rem;
                text-align: center;
            }

            .home-portal-card h3 {
                color: #101820 !important;
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 1.7rem !important;
                line-height: 1 !important;
                margin: 0.5rem 0 1rem !important;
            }

            .home-portal-card img {
                height: 7rem;
                object-fit: contain;
                width: auto;
            }

            .home-portal-card:hover {
                transform: translateY(-4px);
                transition: transform 180ms ease;
            }

            .stApp div[data-testid="stImage"] img {
                border: 1px solid #31434a;
                border-radius: 0.85rem;
            }

            .stApp div.stButton > button {
                background: #0d8b83 !important;
                border-color: #0d8b83 !important;
                color: #ffffff !important;
            }

            .stApp div.stButton > button:hover {
                background: #08766f !important;
                border-color: #08766f !important;
                transform: translateY(-2px);
            }

            @media (max-width: 640px) {
                .block-container {
                    padding-left: 1rem !important;
                    padding-right: 1rem !important;
                }

                .home-section-title {
                    font-size: 1.35rem;
                    margin-top: 2rem;
                }

                .home-feature-card,
                .home-step-card,
                .home-portal-card {
                    min-height: 0;
                }
            }
        </style>  

                """
            ,unsafe_allow_html=True)
    

def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #f2eee7 !important;
                }

                .stApp [data-testid="stHeader"] {
                    background: transparent !important;
                }

                .stApp [data-testid="stTextInput"] input,
                .stApp [data-testid="stNumberInput"] input,
                .stApp [data-testid="stTextArea"] textarea {
                    background: #fffdf9 !important;
                    border: 1px solid #c8d1ce !important;
                    border-radius: 0.75rem !important;
                    color: #101820 !important;
                    padding: 0.8rem 1rem !important;
                }

                .stApp [data-testid="stTextInput"] input:focus,
                .stApp [data-testid="stNumberInput"] input:focus,
                .stApp [data-testid="stTextArea"] textarea:focus {
                    border-color: #0d8b83 !important;
                    box-shadow: 0 0 0 2px rgba(13, 139, 131, 0.14) !important;
                }

                .stApp [data-testid="stCameraInput"],
                .stApp [data-testid="stFileUploader"] {
                    background: #fffdf9 !important;
                    border: 1px dashed #9aaba8 !important;
                    border-radius: 1rem !important;
                    padding: 0.75rem !important;
                }

                .stApp label,
                .stApp .stMarkdown p {
                    color: #40505a;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    

def style_base_layout():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                
         /* Hide Top Bar of streamlit */
                
            #MainMenu, footer, header {
                visibility: hidden;
            }
                
            .block-container {
                padding-top:1.5rem !important;    
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 1important;
                margin-bottom:0rem !important;
            }
                

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
            }
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif;    
            }
                

            button{
                border-radius: 1.5rem !important;
                background-color: #0d8b83 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="primary"],
            div.stButton > button[kind="primary"] {
                background-color: #0d8b83 !important;
                border-color: #0d8b83 !important;
                color: #ffffff !important;
            }

            button[kind="primary"]:hover,
            div.stButton > button[kind="primary"]:hover {
                background-color: #08766f !important;
                border-color: #08766f !important;
            }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #c44b3e !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]:hover {
                background-color: #a83b32 !important;
            }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: #dbe9e5 !important;
                color: #101820 !important;
                padding: 10px 20px !important;
                border: 1px solid #b8cbc7 !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]:hover {
                background-color: #c8ded9 !important;
                border-color: #0d8b83 !important;
            }

            .stApp [data-testid="stMetric"] {
                background: #fffdf9 !important;
                border: 1px solid #c8d1ce !important;
                border-radius: 0.85rem !important;
                padding: 0.8rem 1rem !important;
            }

            .stApp [data-testid="stDataFrame"] {
                border: 1px solid #c8d1ce !important;
                border-radius: 0.85rem !important;
                overflow: hidden !important;
            }

            button:hover{
                transform :scale(1.05);
                filter: brightness(0.9);
                }
        </style>  

                """
            ,unsafe_allow_html=True)