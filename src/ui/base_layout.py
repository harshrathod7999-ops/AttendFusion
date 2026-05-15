import streamlit as st





def style_background_home():
        st.markdown("""
        <style>

        .stApp{
            background: #5865F2 !important;
        }
                    
        .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    }

        </style>
    """,
    unsafe_allow_html=True
    )
        
def style_background_dashboard():
        st.markdown("""
        <style>

        .stApp{
            background: #E0E3FF !important;
        }

        </style>
    """,
    unsafe_allow_html=True
    )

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
                color: black !important;
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:0.9 1important;
                margin-bottom:0rem !important;
                
            }
                    
            h2 {
                color: black !important;
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height:1.1 1important;
                margin-bottom:0rem !important;
            }
                    
            h3, h4, p {
                font-family: 'Outfit', sans-serif;    
            }
                    

            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }
                    
            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }
                    
            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }
                    
            button:hover{
                transform :scale(1.05)}
                    

            /* Full Input Container */
            [data-testid="stTextInputRootElement"] {
                background-color: #F5F5F5 !important;
                border-radius: 12px !important;
                border: none !important;
                padding: 4px 10px !important;
            }

            /* Actual Input Field */
            .stTextInput input {
                background-color: #F5F5F5 !important;
                color: #222222 !important;
                border: none !important;
                box-shadow: none !important;
                font-size: 16px !important;
            }

            /* Placeholder Text */
            .stTextInput input::placeholder {
                color: #777777 !important;
            }

            /* Eye Button Area */
            [data-testid="stTextInputRootElement"] button {
                background-color: #F5F5F5 !important;
                color: #5865F2 !important;
                border: none !important;
            }
            [data-testid="stCameraInput"] label {
                color: black !important;
                font-weight: 600 !important;
            }

        </style>
    """,
    unsafe_allow_html=True
    )