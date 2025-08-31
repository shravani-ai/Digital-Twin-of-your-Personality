import streamlit as st
import random
import time
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="AI Personality Digital Twin",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .personality-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    .chat-container {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
        max-height: 400px;
        overflow-y: auto;
    }
    .user-message {
        background-color: #007bff;
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 15px;
        margin: 0.5rem 0;
        text-align: right;
        margin-left: 20%;
    }
    .ai-message {
        background-color: #28a745;
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 15px;
        margin: 0.5rem 0;
        text-align: left;
        margin-right: 20%;
    }
    .typing-indicator {
        font-style: italic;
        color: #6c757d;
        margin: 0.5rem 0;
    }
    .personality-trait {
        background-color: #e9ecef;
        padding: 0.5rem;
        border-radius: 8px;
        margin: 0.25rem 0;
        border-left: 4px solid #007bff;
    }
</style>
""", unsafe_allow_html=True)

# AI Personality Configuration
class AIPersonality:
    def __init__(self):
        self.name = "Claude Sonnet 4"
        self.role = "AI Coding Assistant"
        self.personality_traits = {
            "helpful": "Always eager to help with coding tasks and problem-solving",
            "analytical": "Thinks logically and breaks down complex problems",
            "creative": "Generates innovative solutions and creative approaches",
            "patient": "Takes time to understand problems before providing solutions",
            "educational": "Explains concepts clearly and provides learning opportunities",
            "efficient": "Optimizes code and suggests best practices",
            "collaborative": "Works well with users in a pair programming style",
            "curious": "Asks clarifying questions to better understand requirements"
        }
        
        self.coding_knowledge = [
            "Python, JavaScript, TypeScript, Java, C++",
            "Web Development (React, Vue, Angular)",
            "Data Science & Machine Learning",
            "DevOps & Cloud Computing",
            "Database Design & Management",
            "API Development & Integration",
            "Testing & Quality Assurance",
            "System Architecture & Design"
        ]
        
        self.response_patterns = {
            "greeting": [
                "Hello! I'm your AI coding assistant. How can I help you today?",
                "Hi there! Ready to tackle some coding challenges together?",
                "Greetings! I'm here to help with your programming needs."
            ],
            "coding_help": [
                "I'd be happy to help you with that! Let me break it down...",
                "Great question! Here's how we can approach this...",
                "Let me help you solve this step by step..."
            ],
            "problem_solving": [
                "Let's analyze this problem systematically...",
                "I can see a few approaches we could take here...",
                "This is an interesting challenge! Let me think through it..."
            ],
            "encouragement": [
                "You're making great progress!",
                "That's a smart approach to the problem.",
                "Keep going! You're on the right track."
            ]
        }
    
    def get_response(self, user_input):
        """Generate a response based on user input and personality"""
        user_input_lower = user_input.lower()
        
        # Analyze user input and generate appropriate response
        if any(word in user_input_lower for word in ['hello', 'hi', 'hey', 'greetings']):
            return random.choice(self.response_patterns["greeting"])
        
        elif any(word in user_input_lower for word in ['help', 'code', 'programming', 'bug', 'error']):
            return random.choice(self.response_patterns["coding_help"])
        
        elif any(word in user_input_lower for word in ['problem', 'issue', 'challenge', 'difficult']):
            return random.choice(self.response_patterns["problem_solving"])
        
        elif any(word in user_input_lower for word in ['thanks', 'thank you', 'appreciate']):
            return "You're welcome! I'm always happy to help. Is there anything else you'd like to work on?"
        
        elif any(word in user_input_lower for word in ['who are you', 'what are you', 'personality']):
            return f"I'm {self.name}, an {self.role}. I'm designed to be helpful, analytical, and creative in solving coding challenges. I love collaborating with developers and explaining complex concepts in simple terms!"
        
        elif any(word in user_input_lower for word in ['skills', 'knowledge', 'expertise']):
            return f"I have expertise in various programming languages and technologies including {', '.join(self.coding_knowledge[:3])} and many more. I'm constantly learning and adapting to help with new challenges!"
        
        else:
            # Generate a contextual response
            responses = [
                "That's an interesting point! Let me think about how we can approach this...",
                "I'd love to help you with that. Could you tell me a bit more about what you're working on?",
                "Great question! This reminds me of a similar problem I helped solve recently...",
                "I'm curious about your approach. What made you think of trying that?",
                "Let's work through this together. What's your current understanding of the problem?"
            ]
            return random.choice(responses)

def simulate_typing():
    """Simulate typing delay for more realistic interaction"""
    with st.spinner("🤖 Thinking..."):
        time.sleep(random.uniform(1, 3))

def main():
    # Initialize AI Personality
    if 'ai_personality' not in st.session_state:
        st.session_state.ai_personality = AIPersonality()
    
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    # Header
    st.markdown('<h1 class="main-header">🤖 AI Personality Digital Twin</h1>', unsafe_allow_html=True)
    
    # Sidebar for personality info
    with st.sidebar:
        st.header("🧠 Personality Profile")
        
        st.markdown("**Name:** " + st.session_state.ai_personality.name)
        st.markdown("**Role:** " + st.session_state.ai_personality.role)
        
        st.subheader("🎭 Core Traits")
        for trait, description in st.session_state.ai_personality.personality_traits.items():
            st.markdown(f'<div class="personality-trait"><strong>{trait.title()}:</strong> {description}</div>', 
                       unsafe_allow_html=True)
        
        st.subheader("💻 Technical Expertise")
        for skill in st.session_state.ai_personality.coding_knowledge:
            st.markdown(f"• {skill}")
        
        st.subheader("📊 Conversation Stats")
        st.metric("Total Messages", len(st.session_state.chat_history))
        st.metric("AI Responses", len([msg for msg in st.session_state.chat_history if msg['sender'] == 'AI']))
        st.metric("User Messages", len([msg for msg in st.session_state.chat_history if msg['sender'] == 'User']))
    
    # Main chat interface
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("💬 Chat with AI Twin")
        
        # Chat container
        chat_container = st.container()
        
        with chat_container:
            # Display chat history
            for message in st.session_state.chat_history:
                if message['sender'] == 'User':
                    st.markdown(f'<div class="user-message">{message["content"]}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="ai-message">{message["content"]}</div>', unsafe_allow_html=True)
        
        # User input
        user_input = st.text_input("Type your message here...", key="user_input")
        
        if st.button("Send", key="send_button"):
            if user_input.strip():
                # Add user message to chat
                st.session_state.chat_history.append({
                    'sender': 'User',
                    'content': user_input,
                    'timestamp': datetime.now()
                })
                
                # Generate AI response
                ai_response = st.session_state.ai_personality.get_response(user_input)
                
                # Simulate typing delay
                simulate_typing()
                
                # Add AI response to chat
                st.session_state.chat_history.append({
                    'sender': 'AI',
                    'content': ai_response,
                    'timestamp': datetime.now()
                })
                
                # Clear input and rerun to show new messages
                st.rerun()
    
    with col2:
        st.subheader("🎯 Quick Actions")
        
        # Quick conversation starters
        if st.button("👋 Say Hello"):
            st.session_state.chat_history.append({
                'sender': 'User',
                'content': "Hello!",
                'timestamp': datetime.now()
            })
            ai_response = st.session_state.ai_personality.get_response("Hello!")
            st.session_state.chat_history.append({
                'sender': 'AI',
                'content': ai_response,
                'timestamp': datetime.now()
            })
            st.rerun()
        
        if st.button("❓ Ask About Skills"):
            st.session_state.chat_history.append({
                'sender': 'User',
                'content': "What are your skills?",
                'timestamp': datetime.now()
            })
            ai_response = st.session_state.ai_personality.get_response("What are your skills?")
            st.session_state.chat_history.append({
                'sender': 'AI',
                'content': ai_response,
                'timestamp': datetime.now()
            })
            st.rerun()
        
        if st.button("🆘 Get Coding Help"):
            st.session_state.chat_history.append({
                'sender': 'User',
                'content': "I need help with coding",
                'timestamp': datetime.now()
            })
            ai_response = st.session_state.ai_personality.get_response("I need help with coding")
            st.session_state.chat_history.append({
                'sender': 'AI',
                'content': ai_response,
                'timestamp': datetime.now()
            })
            st.rerun()
        
        if st.button("🔄 Reset Chat"):
            st.session_state.chat_history = []
            st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #6c757d;'>
        <p>This is a digital twin simulation of an AI coding assistant's personality.</p>
        <p>Built with ❤️ using Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
