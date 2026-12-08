import altair as alt
from datetime import datetime
import pandas as pd
import streamlit as st
import os
from database import get_all_incidents, update_review_status

from motion_detector import detect_objects
from video_analyzer import get_video_info, analyze_video
from agent import agent
from report_generator import generate_report

st.set_page_config(
    page_title="SafeWatch AI",
    page_icon="🛡️",
    layout="wide"
)
st.markdown("""
<style>
[data-testid="stFileUploaderDropzone"] {
    background: #10243D;
    border: 2px dashed #168DE5;
    border-radius: 12px;
}

[data-testid="stFileUploaderDropzone"] button {
    background: #0878D1;
    color: white;
    border: none;
}

[data-testid="stFileUploaderDropzone"] button:hover {
    background: #168DE5;
}

[data-testid="stFileUploaderDropzoneInstructions"] {
    color: #B8DFFF;
}


/* Main Background */
.stApp {
    background: linear-gradient(135deg, #080D18, #101B30, #080D18);
    color: #EAF2FF;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101A2B, #080D18);
    border-right: 1px solid #243B5A;
}

/* Main Headings */
h1 {
    color: #62B6FF !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #8CCBFF !important;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #172944, #101B30);
    border: 1px solid #28517A;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 4px 18px rgba(0, 100, 255, 0.12);
}

/* Metric Values */
[data-testid="stMetricValue"] {
    color: #55B7FF;
    font-weight: bold;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #0878D1, #155EAA);
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 22px;
    font-weight: bold;
}

.stButton > button:hover {
    background: #168DE5;
    color: white;
    border: 1px solid #62B6FF;
}

/* Data Tables */
[data-testid="stDataFrame"] {
    border: 1px solid #28517A;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #294563;
}

/* Sidebar Text */
[data-testid="stSidebar"] p {
    color: #B8CCE5;
}

/* Activity Description Text Area */
[data-testid="stTextArea"] textarea {
    background-color: #10243D !important;
    color: #FFFFFF !important;
    border: 1px solid #168DE5 !important;
    border-radius: 10px !important;
    caret-color: #55B7FF;
}

[data-testid="stTextArea"] textarea::placeholder {
    color: #B8DFFF !important;
    opacity: 1 !important;
}
/* Dark Theme for All Data Tables */
[data-testid="stDataFrame"] {
    background-color: #0F172A;
    border: 1px solid #1E3A5F;
    border-radius: 10px;
    overflow: hidden;
}

[data-testid="stDataFrame"] * {
    color: #E2E8F0 !important;
}

[data-testid="stTable"] {
    background-color: #0F172A !important;
    color: #E2E8F0 !important;
}

[data-testid="stTable"] th {
    background-color: #172554 !important;
    color: #93C5FD !important;
}

[data-testid="stTable"] td {
    background-color: #0F172A !important;
    color: #E2E8F0 !important;
}
.stSelectbox label,
.stRadio label {
    color: #FFFFFF !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}
.stFileUploader label {
    color: #FFFFFF !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}
[data-testid="stMetricLabel"] {
    color: #FFFFFF !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}

[data-testid="stMetricLabel"] p {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}


</style>
""", unsafe_allow_html=True)


st.sidebar.title("🛡️ SafeWatch AI")
st.sidebar.caption("AI Surveillance Dashboard")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Video Analysis", "Incident Reports"]
)

st.sidebar.divider()

st.sidebar.markdown("""
<div style="
    background-color: #172554;
    color: #93C5FD;
    padding: 12px;
    border-radius: 8px;
    border: 1px solid #1E40AF;
    font-size: 14px;
    font-weight: 600;
">
    ● System Status: Ready
</div>
""", unsafe_allow_html=True)
def style_status(value):
    if value == "Pending":
        return "background-color: #5C4618; color: #FFD166;"
    elif value == "Confirmed":
        return "background-color: #145A42; color: #7CFFB2;"
    elif value == "Dismissed":
        return "background-color: #642D38; color: #FF9AA9;"
    return ""



if page == "Dashboard":
    st.image("safewatch_banner_clean.png", use_container_width=True)

    if st.button("🔄 Refresh Dashboard"):
        st.rerun()

    incidents = get_all_incidents()
    st.caption(
        "🕒 Last Updated: " +
        datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
    )

    columns = [
        "Incident ID",
        "Video Name",
        "Activity",
        "Timestamp",
        "Alert Status",
        "Review Status"
    ]

    df = pd.DataFrame(incidents, columns=columns)

    total = len(df)

    if total > 0:
        pending = (df["Review Status"] == "Pending").sum()
        confirmed = (df["Review Status"] == "Confirmed").sum()
        dismissed = (df["Review Status"] == "Dismissed").sum()
    else:
        pending = 0
        confirmed = 0
        dismissed = 0

    st.markdown(f"""
    <div style="
        background: linear-gradient(120deg, #07182D, #123B65);
        padding: 28px;
        border-radius: 15px;
        border: 1px solid #168DE5;
        margin-bottom: 25px;
    ">
        <h1 style="color:#55B7FF; margin:0;">
            🛡️ SafeWatch AI
        </h1>
        <h3 style="color:white;">
            Unusual Activity Detection System
        </h3>
        <p style="color:#B8DFFF;">
            AI-powered CCTV Analysis and Incident Monitoring
        </p>
        <hr style="border-color:#28517A;">
        <div style="display:flex; justify-content:space-between;
                    flex-wrap:wrap; gap:15px;">
            <div>
                <h4 style="color:#8CCBFF;">Total Incidents</h4>
                <h2 style="color:white;">{total}</h2>
            </div>
            <div>
                <h4 style="color:#FFC45C;">Pending Reviews</h4>
                <h2 style="color:white;">{pending}</h2>
            </div>
            <div>
                <h4 style="color:#48D9A0;">Confirmed</h4>
                <h2 style="color:white;">{confirmed}</h2>
            </div>
            <div>
                <h4 style="color:#FF8293;">Dismissed</h4>
                <h2 style="color:white;">{dismissed}</h2>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.subheader("📌 Incident Activity Overview")

    if total > 0:
        activity_counts = df["Activity"].value_counts()

        activity_chart = alt.Chart(
    activity_counts.rename_axis("Activity").reset_index(name="Count")
).mark_bar(
    color="#3B82F6",
    cornerRadiusTopLeft=6,
    cornerRadiusTopRight=6
).encode(
    x=alt.X("Activity:N", title="Activity"),
    y=alt.Y("Count:Q", title="Number of Incidents"),
    tooltip=["Activity", "Count"]
).properties(
    height=300
).configure(
    background="#0F172A"
).configure_axis(
    labelColor="#E2E8F0",
    titleColor="#93C5FD",
    gridColor="#1E3A5F"
)

        st.altair_chart(activity_chart, use_container_width=True)

    else:
        st.info("No activity data available yet.")

    st.subheader("📊 Incident Review Statistics")
    if total > 0:
        review_counts = df["Review Status"].value_counts()
        review_chart = alt.Chart(
    review_counts.rename_axis("Review Status").reset_index(name="Count")
).mark_bar(
    color="#2563EB",
    cornerRadiusTopLeft=6,
    cornerRadiusTopRight=6
).encode(
    x=alt.X("Review Status:N", title="Review Status"),
    y=alt.Y("Count:Q", title="Number of Incidents"),
    tooltip=["Review Status", "Count"]
).properties(
    height=300
).configure(
    background="#0F172A"
).configure_axis(
    labelColor="#E2E8F0",
    titleColor="#93C5FD",
    gridColor="#1E3A5F"
)

        st.altair_chart(review_chart, use_container_width=True)

        st.subheader("🕒 Recent Incidents")

        recent_df = df.head(5).copy()

        styled_df = (
            recent_df.style
            .map(style_status, subset=["Review Status"])
            .set_properties(**{
                "background-color": "#0F172A",
                "color": "#E2E8F0",
                "border-color": "#1E3A5F"
            })
            .set_table_styles([
                {
                    "selector": "th",
                    "props": [
                        ("background-color", "#172554"),
                        ("color", "#93C5FD"),
                        ("border", "1px solid #1E3A5F")
                    ]
                },
                {
                    "selector": "td",
                    "props": [
                        ("border", "1px solid #1E3A5F")
                    ]
                }
            ])
        )

        st.dataframe(
            styled_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No incidents available yet.")

    st.divider()
    st.info("Select Video Analysis to upload a CCTV video.")
elif page == "Video Analysis":

    st.title("📹 Video Analysis")

    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #07182D, #123B65);
        padding: 22px;
        border-radius: 12px;
        border: 1px solid #168DE5;
        margin-bottom: 20px;
    ">
        <h2 style="color:#55B7FF;">AI Video Monitoring</h2>
        <p style="color:#D6E9FF;">
            Upload your recorded CCTV footage to analyze objects
            and generate incident alerts for human review.
        </p>
    </div>
    """, unsafe_allow_html=True)


   
    st.subheader("📁 Upload CCTV Footage")

    st.caption("Supported formats: MP4, AVI, MOV")

    uploaded_file = st.file_uploader(
        "Select a video file for analysis",
        type=["mp4", "avi", "mov"],
        help="Upload a recorded CCTV video from your computer."
    )


    if uploaded_file is not None:

        os.makedirs("uploads", exist_ok=True)

        video_path = os.path.join("uploads", uploaded_file.name)

        with open(video_path, "wb") as file:
            file.write(uploaded_file.getbuffer())

        
        st.success("Video uploaded successfully!")

        video_info = get_video_info(video_path)

        st.subheader("🎬 Uploaded Video Information")

        info1, info2, info3 = st.columns(3)

        info1.metric("Video FPS", video_info["fps"])
        info2.metric("Total Frames", video_info["total_frames"])
        info3.metric("Resolution", 
                     f'{video_info["width"]} × {video_info["height"]}')

        st.video(video_path)

       
       
        st.subheader("📝 Incident Information")

        activity = st.text_area(
            "Activity Description",
            placeholder="Example: Person standing near the entrance for a long time...",
            height=100
        )

        is_unusual = st.checkbox(
            "🚨 Flag this activity for human review"
        )

       
        st.divider()

        
        if st.button(
            "🛡️ START AI VIDEO ANALYSIS",
            use_container_width=True
        ):

            if not activity.strip():
                st.warning("Please enter an activity description.")

            else:
                try:
                    with st.spinner("Analyzing video..."):

                        info = get_video_info(video_path)
                        frames = analyze_video(video_path)

                        detected_objects, max_motion_regions = detect_objects(
                            video_path
                        )

                        initial_state = {
                            "video_name": info["video_name"],
                            "activity": activity,
                            "is_unusual": is_unusual,
                            "detected_objects": list(detected_objects),
                            "max_motion_regions": max_motion_regions,
                            "message": "",
                            "incident_id": 0
                        }

                        result = agent.invoke(initial_state)

                    st.success("Video analysis completed!")

                    st.subheader("📊 AI Analysis Results")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.metric(
                            "🎞️ Frames Processed",
                            frames
                        )

                    with col2:
                        st.metric(
                            "🔍 Motion Detected",
                            "Yes" if detected_objects else "No"
                        )

                    with col3:
                        st.metric(
                            "📍 Maximum Moving Regions",
                            max_motion_regions
                        )

                    st.divider()

                    with st.container(border=True):

                        st.subheader("🔍 Detected Activity")

                        if detected_objects:
                            for obj in detected_objects:
                                st.markdown(f"🔹 **{obj.title()}**")
                        else:
                            st.info("No movement detected.")

                    with st.container(border=True):

                        st.subheader("🤖 AI Agent Result")

                        st.info(result["message"])

                        st.write(
                            "**Incident ID:**",
                            result["incident_id"]
                        )

                    with st.container(border=True):

                        st.subheader("📄 Incident Report")

                        report_path = generate_report()

                        st.success(
                            "Incident report generated successfully!"
                        )

                        st.code(report_path)

                except Exception as e:

                    st.error(f"Analysis failed: {e}")





elif page == "Incident Reports":

    st.title("🚨 Incident Reports")
    st.write("View all generated incidents from the database.")

    incidents = get_all_incidents()

    if incidents:

        columns = [
            "Incident ID",
            "Video Name",
            "Activity",
            "Timestamp",
            "Alert Status",
            "Review Status"
        ]

        df = pd.DataFrame(incidents, columns=columns)

        incident_styled_df = (
            df.style
            .map(style_status, subset=["Review Status"])
            .set_properties(**{
                "background-color": "#0F172A",
                "color": "#E2E8F0",
                "border-color": "#1E3A5F"
            })
            .set_table_styles([
                {
                    "selector": "th",
                    "props": [
                        ("background-color", "#172554"),
                        ("color", "#93C5FD"),
                        ("border", "1px solid #1E3A5F")
                    ]
                },
                {
                    "selector": "td",
                    "props": [
                        ("border", "1px solid #1E3A5F")
                    ]
                }
            ])
        )

        st.dataframe(
            incident_styled_df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()
        st.subheader("Review Incident")

        incident_ids = [row[0] for row in incidents]

        selected_id = st.selectbox(
            "Select Incident ID",
            incident_ids
        )

        selected_status = st.radio(
            "Select Review Status",
            ["Confirmed", "Dismissed"],
            horizontal=True
        )

        if st.button("Update Review Status"):

            update_review_status(
                selected_id,
                selected_status
            )

            st.success(
                f"Incident {selected_id} updated to {selected_status}!"
            )

            st.rerun()

    else:
        st.info("No incidents found in the database.")
