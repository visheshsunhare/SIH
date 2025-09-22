import streamlit as st
import numpy as np
import pandas as pd
from datetime import datetime
import json
from google import genai
from PIL import Image
import plotly.graph_objects as go
from plotly.subplots import make_subplots


# Configure Gemini AI
def configure_gemini():
    """Configure Gemini AI with API key"""
    try:
        # You need to set your API key here or via environment variable
        api_key = 'AIzaSyDECvAoFptBxr-ed-Wy1Ru6fu4R59RzhVI'
        if api_key == "AIzaSyDECvAoFptBxr-ed-Wy1Ru6fu4R59RzhVI":
            st.warning("⚠️ Please set your Gemini API key in secrets.toml or environment variables")
            return None
        genai.Client(api_key=api_key)
    except Exception as e:
        st.error(f"Error configuring Gemini: {str(e)}")
        return None

# Initialize session state
def initialize_session_state():
    """Initialize all session state variables"""
    if 'astronaut_data' not in st.session_state:
        st.session_state.astronaut_data = {
            'crew_001': {
                'name': 'Dr. Rajesh Kumar',
                'age': 35,
                'mission_duration': 180,
                'specialization': 'Astrophysicist',
                'medical_history': ['Mild hypertension', 'Previous space missions: 2'],
                'baseline_vitals': {'heart_rate': 72, 'blood_pressure': '120/80', 'stress_level': 2},
                'psychological_profile': 'Resilient, analytical, team-oriented'
            },
            'crew_002': {
                'name': 'Dr. Priya Sharma',
                'age': 32,
                'mission_duration': 180,
                'specialization': 'Mission Specialist',
                'medical_history': ['Allergies to certain medications', 'Previous space missions: 1'],
                'baseline_vitals': {'heart_rate': 68, 'blood_pressure': '115/75', 'stress_level': 1},
                'psychological_profile': 'Adaptive, communicative, problem-solver'
            }
        }
    
    if 'current_session' not in st.session_state:
        st.session_state.current_session = {
            'start_time': datetime.now(),
            'interactions': [],
            'emotion_history': [],
            'vitals_history': []
        }
    
    if 'selected_astronaut' not in st.session_state:
        st.session_state.selected_astronaut = 'crew_001'
    
    if 'gemini_model' not in st.session_state:
        st.session_state.gemini_model = configure_gemini()

# Emotion detection simulation (placeholder for actual ML model)
def analyze_emotion_from_image(image):
    """Simulate emotion detection from facial expressions"""
    emotions = ['happy', 'sad', 'angry', 'anxious', 'neutral', 'stressed', 'tired']
    # In real implementation, this would use a trained ML model
    detected_emotion = np.random.choice(emotions, p=[0.2, 0.1, 0.05, 0.15, 0.3, 0.1, 0.1])
    confidence = np.random.uniform(0.7, 0.95)
    
    return {
        'primary_emotion': detected_emotion,
        'confidence': confidence,
        'secondary_emotions': {
            emotion: np.random.uniform(0.1, 0.4) for emotion in emotions if emotion != detected_emotion
        }
    }

def analyze_voice_emotion(audio_data=None):
    """Simulate voice emotion analysis"""
    voice_emotions = ['calm', 'stressed', 'excited', 'fatigued', 'concerned', 'confident']
    detected_emotion = np.random.choice(voice_emotions, p=[0.25, 0.2, 0.1, 0.2, 0.15, 0.1])
    
    return {
        'voice_emotion': detected_emotion,
        'stress_level': np.random.uniform(1, 5),
        'vocal_indicators': ['pitch_variation', 'speech_rate', 'volume_level']
    }

# Health monitoring functions
def generate_vital_signs():
    """Generate simulated vital signs"""
    base_heart_rate = 70
    base_bp_systolic = 120
    base_bp_diastolic = 80
    
    return {
        'heart_rate': base_heart_rate + np.random.normal(0, 5),
        'blood_pressure': f"{int(base_bp_systolic + np.random.normal(0, 10))}/{int(base_bp_diastolic + np.random.normal(0, 5))}",
        'oxygen_saturation': np.random.uniform(95, 100),
        'body_temperature': np.random.uniform(36.1, 37.2),
        'stress_hormones': np.random.uniform(0.5, 3.0)
    }

def assess_psychological_state(emotion_data, voice_data, vitals):
    """Assess overall psychological state"""
    stress_indicators = []
    risk_level = 'LOW'
    
    if emotion_data['primary_emotion'] in ['stressed', 'anxious', 'angry']:
        stress_indicators.append('Negative emotional state detected')
        risk_level = 'MEDIUM'
    
    if voice_data['stress_level'] > 3:
        stress_indicators.append('Elevated vocal stress indicators')
        risk_level = 'MEDIUM'
    
    if vitals['heart_rate'] > 85:
        stress_indicators.append('Elevated heart rate')
        if risk_level == 'MEDIUM':
            risk_level = 'HIGH'
    
    return {
        'risk_level': risk_level,
        'stress_indicators': stress_indicators,
        'recommendations': generate_recommendations(risk_level, stress_indicators)
    }

def generate_recommendations(risk_level, stress_indicators):
    """Generate personalized recommendations"""
    recommendations = []
    
    if risk_level == 'LOW':
        recommendations = [
            "Continue with current activities",
            "Maintain regular sleep schedule",
            "Consider a brief mindfulness exercise"
        ]
    elif risk_level == 'MEDIUM':
        recommendations = [
            "Take a 10-minute break from current tasks",
            "Practice deep breathing exercises",
            "Consider speaking with a crew member",
            "Review mission timeline for schedule adjustments"
        ]
    else:  # HIGH
        recommendations = [
            "Immediate consultation with ground medical team recommended",
            "Pause non-critical activities",
            "Initiate stress management protocol",
            "Consider mission schedule modification"
        ]
    
    return recommendations

# Conversational AI functions
def get_ai_response(user_input, context):
    """Get response from Gemini AI"""
    try:
        prompt = f"""
        You are MAITRI, an AI assistant designed specifically for astronaut psychological and physical well-being aboard the Bhartiya Antariksh Station (BAS). 

        Context about the astronaut:
        - Name: {context.get('name', 'Unknown')}
        - Mission Duration: {context.get('mission_duration', 'Unknown')} days
        - Current emotional state: {context.get('current_emotion', 'Unknown')}
        - Stress level: {context.get('stress_level', 'Unknown')}

        User input: {user_input}

        Provide a supportive, empathetic response that:
        1. Acknowledges their situation
        2. Offers practical advice for space environment
        3. Maintains professional but caring tone
        4. Keeps response concise (2-3 sentences)
        5. Considers the unique challenges of space missions

        Response:
        """
        
        response = genai.Client(api_key='AIzaSyDECvAoFptBxr-ed-Wy1Ru6fu4R59RzhVI').models.generate_content(
            model='gemini-2.0-flash',
            contents = prompt
        )
        return response.text
    except Exception as e:
        return f"I'm here to help, but I'm experiencing technical difficulties. Please try again or contact ground support if needed."

# UI Components
def create_astronaut_profile_sidebar():
    """Create astronaut profile in sidebar"""
    st.sidebar.header("👨‍🚀 Astronaut Profile")
    
    astronaut_id = st.sidebar.selectbox(
        "Select Astronaut:",
        list(st.session_state.astronaut_data.keys()),
        format_func=lambda x: st.session_state.astronaut_data[x]['name']
    )
    
    st.session_state.selected_astronaut = astronaut_id
    astronaut = st.session_state.astronaut_data[astronaut_id]
    
    st.sidebar.write(f"**Name:** {astronaut['name']}")
    st.sidebar.write(f"**Age:** {astronaut['age']}")
    st.sidebar.write(f"**Mission Duration:** {astronaut['mission_duration']} days")
    st.sidebar.write(f"**Specialization:** {astronaut['specialization']}")
    
    with st.sidebar.expander("Medical History"):
        for item in astronaut['medical_history']:
            st.write(f"• {item}")
    
    with st.sidebar.expander("Baseline Vitals"):
        for key, value in astronaut['baseline_vitals'].items():
            st.write(f"• {key.replace('_', ' ').title()}: {value}")

def create_emotion_monitoring_tab():
    """Create emotion monitoring interface"""
    st.header("🎭 Emotion & Mood Monitoring")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Facial Expression Analysis")
        
        # Camera input simulation
        camera_option = st.selectbox("Camera Source:", ["Webcam", "Upload Image", "Simulate"])
        
        if camera_option == "Upload Image":
            uploaded_file = st.file_uploader("Upload an image", type=['png', 'jpg', 'jpeg'])
            if uploaded_file:
                image = Image.open(uploaded_file)
                st.image(image, caption="Analyzing facial expressions...", width=400)
                
                if st.button("Analyze Emotion"):
                    emotion_result = analyze_emotion_from_image(image)
                    st.session_state.current_session['emotion_history'].append({
                        'timestamp': datetime.now(),
                        'result': emotion_result
                    })
        
        elif camera_option == "Simulate":
            if st.button("Generate Simulated Analysis"):
                emotion_result = analyze_emotion_from_image(None)
                st.session_state.current_session['emotion_history'].append({
                    'timestamp': datetime.now(),
                    'result': emotion_result
                })
    
    with col2:
        st.subheader("Voice Analysis")
        
        st.write("🎤 Voice Emotion Detection")
        
        if st.button("Simulate Voice Analysis"):
            voice_result = analyze_voice_emotion()
            st.json(voice_result)
    
    # Display recent emotion analysis
    if st.session_state.current_session['emotion_history']:
        st.subheader("Recent Emotion Analysis")
        latest_emotion = st.session_state.current_session['emotion_history'][-1]
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Primary Emotion", 
                     latest_emotion['result']['primary_emotion'].title(),
                     f"{latest_emotion['result']['confidence']:.2%} confidence")
        
        with col2:
            voice_data = analyze_voice_emotion()  # Get current voice data
            st.metric("Stress Level", 
                     f"{voice_data['stress_level']:.1f}/5",
                     "Voice Analysis")
        
        with col3:
            vitals = generate_vital_signs()
            psychological_state = assess_psychological_state(
                latest_emotion['result'], voice_data, vitals
            )
            
            risk_color = {'LOW': 'green', 'MEDIUM': 'orange', 'HIGH': 'red'}[psychological_state['risk_level']]
            st.markdown(f"<div style='color: {risk_color}; font-weight: bold;'>Risk Level: {psychological_state['risk_level']}</div>", 
                       unsafe_allow_html=True)

def create_health_monitoring_tab():
    """Create health monitoring interface"""
    st.header("❤️ Physical Health Monitoring")
    
    # Generate current vitals
    current_vitals = generate_vital_signs()
    st.session_state.current_session['vitals_history'].append({
        'timestamp': datetime.now(),
        'vitals': current_vitals
    })
    
    # Display current vitals
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Heart Rate", 
                 f"{current_vitals['heart_rate']:.0f} bpm",
                 f"{current_vitals['heart_rate']-70:.0f}")
    
    with col2:
        st.metric("Blood Pressure", current_vitals['blood_pressure'])
    
    with col3:
        st.metric("O₂ Saturation", f"{current_vitals['oxygen_saturation']:.1f}%")
    
    with col4:
        st.metric("Body Temperature", f"{current_vitals['body_temperature']:.1f}°C")
    
    # Health trends visualization
    if len(st.session_state.current_session['vitals_history']) > 1:
        st.subheader("Health Trends")
        
        # Prepare data for plotting
        timestamps = [entry['timestamp'] for entry in st.session_state.current_session['vitals_history']]
        heart_rates = [entry['vitals']['heart_rate'] for entry in st.session_state.current_session['vitals_history']]
        temperatures = [entry['vitals']['body_temperature'] for entry in st.session_state.current_session['vitals_history']]
        
        # Create subplots
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Heart Rate Trend', 'Body Temperature Trend'),
            vertical_spacing=0.1
        )
        
        fig.add_trace(
            go.Scatter(x=timestamps, y=heart_rates, mode='lines+markers', name='Heart Rate'),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Scatter(x=timestamps, y=temperatures, mode='lines+markers', name='Temperature'),
            row=2, col=1
        )
        
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    # Health recommendations
    st.subheader("Health Recommendations")
    
    astronaut = st.session_state.astronaut_data[st.session_state.selected_astronaut]
    if st.session_state.current_session['emotion_history']:
        latest_emotion = st.session_state.current_session['emotion_history'][-1]
        voice_data = analyze_voice_emotion()
        psychological_state = assess_psychological_state(latest_emotion['result'], voice_data, current_vitals)
        
        for i, recommendation in enumerate(psychological_state['recommendations']):
            st.write(f"{i+1}. {recommendation}")

def create_ai_companion_tab():
    """Create AI companion interface"""
    st.header("🤖 MAITRI AI Companion")
    
    # Chat interface
    st.subheader("Interactive Support Session")
    
    # Initialize chat history
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    # Display chat history
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])
    
    # User input
    user_input = st.chat_input("Share how you're feeling or ask for assistance...")
    
    if user_input:
        # Add user message to chat history
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        
        # Get astronaut context
        astronaut = st.session_state.astronaut_data[st.session_state.selected_astronaut]
        context = {
            'name': astronaut['name'],
            'mission_duration': astronaut['mission_duration'],
            'current_emotion': st.session_state.current_session['emotion_history'][-1]['result']['primary_emotion'] if st.session_state.current_session['emotion_history'] else 'Unknown',
            'stress_level': 'Medium'  # Could be calculated from recent data
        }
        
        # Get AI response
        with st.spinner("MAITRI is thinking..."):
            ai_response = get_ai_response(user_input, context)
        
        # Add AI response to chat history
        st.session_state.chat_history.append({"role": "assistant", "content": ai_response})
        
        # Store interaction
        st.session_state.current_session['interactions'].append({
            'timestamp': datetime.now(),
            'user_input': user_input,
            'ai_response': ai_response,
            'context': context
        })
        
        st.rerun()
    
    # Quick action buttons
    st.subheader("Quick Support Options")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🧘 Stress Relief"):
            stress_response = "Let's try a quick breathing exercise. Breathe in slowly for 4 counts, hold for 4, then exhale for 6. The microgravity environment can make stress feel different, but this technique works well in space. Would you like me to guide you through a few more rounds?"
            st.session_state.chat_history.append({"role": "assistant", "content": stress_response})
            st.rerun()
    
    with col2:
        if st.button("😴 Sleep Support"):
            sleep_response = "Sleep in microgravity can be challenging. Try using the eye mask and earplugs provided. The station's lighting cycle is designed to help maintain your circadian rhythm. What specific sleep issues are you experiencing?"
            st.session_state.chat_history.append({"role": "assistant", "content": sleep_response})
            st.rerun()
    
    with col3:
        if st.button("👥 Social Connection"):
            social_response = "Feeling isolated is natural during long missions. Remember that your crewmates are experiencing similar challenges. Consider initiating a group activity or sharing a meal together. Would you like suggestions for team bonding activities suitable for the station?"
            st.session_state.chat_history.append({"role": "assistant", "content": social_response})
            st.rerun()

def create_reports_tab():
    """Create reports and analytics interface"""
    st.header("📊 Mission Health & Wellbeing Reports")
    
    # Summary statistics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        total_interactions = len(st.session_state.current_session['interactions'])
        st.metric("Total Interactions", total_interactions)
    
    with col2:
        emotion_count = len(st.session_state.current_session['emotion_history'])
        st.metric("Emotion Analyses", emotion_count)
    
    with col3:
        vitals_count = len(st.session_state.current_session['vitals_history'])
        st.metric("Health Checkpoints", vitals_count)
    
    # Mission timeline
    if st.session_state.current_session['emotion_history'] or st.session_state.current_session['interactions']:
        st.subheader("Mission Wellbeing Timeline")
        
        # Create timeline data
        timeline_data = []
        
        for emotion_entry in st.session_state.current_session['emotion_history']:
            timeline_data.append({
                'timestamp': emotion_entry['timestamp'],
                'type': 'Emotion Analysis',
                'details': f"Primary: {emotion_entry['result']['primary_emotion']}",
                'confidence': emotion_entry['result']['confidence']
            })
        
        for interaction in st.session_state.current_session['interactions']:
            timeline_data.append({
                'timestamp': interaction['timestamp'],
                'type': 'AI Interaction',
                'details': interaction['user_input'][:50] + "..." if len(interaction['user_input']) > 50 else interaction['user_input'],
                'confidence': None
            })
        
        timeline_df = pd.DataFrame(timeline_data)
        timeline_df = timeline_df.sort_values('timestamp')
        
        # Display timeline
        for _, row in timeline_df.iterrows():
            st.write(f"**{row['timestamp'].strftime('%H:%M:%S')}** - {row['type']}: {row['details']}")
    
    # Generate mission report
    st.subheader("Generate Mission Report")
    
    if st.button("Generate Comprehensive Report"):
        report_data = {
            'astronaut': st.session_state.astronaut_data[st.session_state.selected_astronaut],
            'session_start': st.session_state.current_session['start_time'],
            'total_duration': datetime.now() - st.session_state.current_session['start_time'],
            'interactions': len(st.session_state.current_session['interactions']),
            'emotion_analyses': len(st.session_state.current_session['emotion_history']),
            'health_checkpoints': len(st.session_state.current_session['vitals_history'])
        }
        
        st.json(report_data)
        
        # Option to download report
        report_json = json.dumps(report_data, default=str, indent=2)
        st.download_button(
            label="Download Report",
            data=report_json,
            file_name=f"maitri_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json"
        )

# Main application
def main():
    st.set_page_config(
        page_title="MAITRI - AI Assistant for Astronaut Well-being",
        page_icon="🚀",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    initialize_session_state()
    
    # Create sidebar
    create_astronaut_profile_sidebar()
    
    # Main header
    st.title("🚀 MAITRI - AI Assistant for Astronaut Psychological & Physical Well-being")
    st.markdown("*Bhartiya Antariksh Station (BAS) - Crew Support System*")
    
    # Create tabs
    tabs = st.tabs(["🎭 Emotion Monitoring", "❤️ Health Monitoring", "🤖 AI Companion", "📊 Reports"])
    
    with tabs[0]:
        create_emotion_monitoring_tab()
    
    with tabs[1]:
        create_health_monitoring_tab()
    
    with tabs[2]:
        create_ai_companion_tab()
    
    with tabs[3]:
        create_reports_tab()
    
    # Footer
    st.markdown("---")
    st.markdown("**MAITRI** - Developed for ISRO SIH 2024 | Space Technology Category")

if __name__ == "__main__":
    main()