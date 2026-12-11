import streamlit as st
import string

st.set_page_config(
    page_title="Beyond the Bot",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    background: linear-gradient(120deg, #5B21B6, #8B5CF6);
    padding: 35px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    margin: 0;
}

.hero p {
    color: white;
    font-size: 17px;
    margin-top: 10px;
}

.stButton > button {
    border-radius: 10px;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# Dictionary containing chatbot responses
responses = {
    "happy": [
        "Positive emotion detected.",
        "That's nice! What made you happy today?"
    ],
    "sad": [
        "Negative emotion detected.",
        "I'm sorry to hear that. What made you feel sad?"
    ],
    "stressed": [
        "Stress detected.",
        "That sounds difficult. What is making you stressed?"
    ],
    "nervous": [
        "Nervousness detected.",
        "What are you feeling nervous about?"
    ],
    "excited": [
        "Excitement detected.",
        "That's exciting! Tell me more."
    ],
    "hello": [
        "Greeting detected.",
        "Hello! How are you feeling today?"
    ],
    "tired": [
        "Tiredness detected.",
        "Have you had a long day?"
    ],
    "angry": [
        "Anger detected.",
        "Would you like to talk about what happened?"
    ],
    "confused": [
        "Confusion detected.",
        "What part are you finding confusing?"
    ],
    "lonely": [
        "Loneliness detected.",
        "Would you like to share more about how you feel?"
    ],
    "worried": [
        "Concern detected.",
        "What are you worried about?"
    ]
}


# Generate a chatbot response
def chatbot_response(message, mode):

    message = message.lower()

    for symbol in string.punctuation:
        message = message.replace(symbol, " ")

    words = message.split()

    for keyword in responses:
        if keyword in words:

            if mode == "Robotic":
                return responses[keyword][0], keyword
            else:
                return responses[keyword][1], keyword

    if mode == "Robotic":
        return "No matching keyword found.", "None"
    else:
        return "Can you tell me more?", "None"


# Calculate average rating
def average_rating(ratings, mode):

    total = 0
    count = 0

    for item in ratings:
        if item["mode"] == mode:
            total = total + item["rating"]
            count = count + 1

    if count == 0:
        return 0

    return round(total / count, 2)


# Initialize session data
if "history" not in st.session_state:
    st.session_state.history = []

if "ratings" not in st.session_state:
    st.session_state.ratings = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None

if "rated" not in st.session_state:
    st.session_state.rated = False


# Application header
st.markdown("""
<div class="hero">
    <h1>Beyond the Bot</h1>
    <p>Exploring the ELIZA Effect</p>
    <p>An interactive learning simulator about human-AI interaction.</p>
</div>
""", unsafe_allow_html=True)

st.write(
    "Can a simple computer program appear to understand you? "
    "Explore two chatbot response styles and discover how they work."
)

st.caption(
    "Educational simulator only. This chatbot uses predefined rules "
    "and does not actually understand emotions."
)


# Sidebar
st.sidebar.title("Beyond the Bot")
st.sidebar.caption("CISC 121 | Individual Project")

st.sidebar.divider()

st.sidebar.header("Simulator Settings")

mode = st.sidebar.radio(
    "Choose a response mode:",
    ["Robotic", "Friendly"]
)

if mode == "Robotic":
    st.sidebar.caption(
        "Short, mechanical responses based on keywords."
    )
else:
    st.sidebar.caption(
        "Friendly responses designed to sound conversational."
    )

show_logic = st.sidebar.checkbox(
    "Show behind the scenes",
    value=True
)

st.sidebar.divider()

st.sidebar.subheader("Your Progress")

st.sidebar.metric(
    "Messages Sent",
    len(st.session_state.history)
)

st.sidebar.metric(
    "Responses Rated",
    len(st.session_state.ratings)
)

if st.sidebar.button("Reset Experiment"):

    st.session_state.history = []
    st.session_state.ratings = []
    st.session_state.last_result = None
    st.session_state.rated = False

    st.rerun()

st.sidebar.divider()

st.sidebar.caption(
    "Built with Python and Streamlit"
)


# Application tabs
chat_tab, results_tab, learn_tab = st.tabs(
    ["Chat Simulator", "Experiment Results", "Learn"]
)


# CHAT SIMULATOR
with chat_tab:

    st.header("Chat Simulator")

    st.write(
        "Choose a response mode, enter a message, "
        "and rate how human-like the response feels."
    )

    left, right = st.columns([2, 1])

    with left:

        message = st.text_input(
            "Enter a message:",
            placeholder="Example: I am happy about my grades."
        )

        if st.button("Send Message", type="primary"):

            if message.strip():

                response, keyword = chatbot_response(
                    message, mode
                )

                result = {
                    "message": message,
                    "response": response,
                    "keyword": keyword,
                    "mode": mode
                }

                st.session_state.last_result = result
                st.session_state.history.append(result)
                st.session_state.rated = False

            else:
                st.warning("Please enter a message.")

    with right:

        with st.container(border=True):

            st.subheader("Try These")

            st.write("I am happy about my grades.")
            st.write("I am stressed about exams.")
            st.write("I am not happy.")
            st.write("I feel happy and sad.")
            st.write("I like pizza.")

            st.caption(
                "Try the same message in both modes."
            )


    # Display the latest interaction
    if st.session_state.last_result is not None:

        result = st.session_state.last_result

        st.divider()
        st.subheader("Conversation")

        with st.chat_message("user"):
            st.write(result["message"])

        with st.chat_message("assistant"):
            st.write(result["response"])
            st.caption(result["mode"] + " mode")


        # Show the chatbot's decision process
        if show_logic:

            with st.expander(
                "Behind the Scenes",
                expanded=True
            ):

                st.write(
                    "Follow the steps used to generate the response."
                )

                step1, step2, step3 = st.columns(3)

                with step1:
                    with st.container(border=True):
                        st.caption("STEP 01")
                        st.subheader("Input")
                        st.write(result["message"])

                with step2:
                    with st.container(border=True):
                        st.caption("STEP 02")
                        st.subheader("Keyword")
                        st.write(result["keyword"])

                with step3:
                    with st.container(border=True):
                        st.caption("STEP 03")
                        st.subheader("Rule")

                        if result["keyword"] == "None":
                            st.write("Default response")
                        else:
                            st.write("Keyword matching")

                st.caption(
                    "The chatbot selected a response from a "
                    "dictionary without understanding your message."
                )


        # Rating section
        with st.container(border=True):

            st.subheader("Rate the Response")

            rating = st.slider(
                "How human-like did the response feel?",
                1, 5, 3,
                key="rating_" + str(
                    len(st.session_state.history)
                )
            )

            st.caption(
                "1 = Very robotic | 5 = Very human-like"
            )

            if st.button(
                "Submit Rating",
                type="primary",
                disabled=st.session_state.rated
            ):

                st.session_state.ratings.append({
                    "mode": result["mode"],
                    "rating": rating
                })

                st.session_state.rated = True
                st.rerun()

            if st.session_state.rated:
                st.success("Your rating has been recorded.")


    # Conversation history
    st.divider()

    with st.expander("Conversation History"):

        if len(st.session_state.history) == 0:
            st.write("Your conversations will appear here.")

        else:

            for item in reversed(st.session_state.history):

                st.write("**You:**", item["message"])
                st.write("**Bot:**", item["response"])
                st.caption("Mode: " + item["mode"])

                st.divider()


# EXPERIMENT RESULTS
with results_tab:

    st.header("Experiment Results")

    st.write(
        "Compare your impressions of the two chatbot response styles."
    )

    robotic_average = average_rating(
        st.session_state.ratings, "Robotic"
    )

    friendly_average = average_rating(
        st.session_state.ratings, "Friendly"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        with st.container(border=True):
            st.metric(
                "Messages",
                len(st.session_state.history)
            )

    with col2:
        with st.container(border=True):
            st.metric(
                "Ratings",
                len(st.session_state.ratings)
            )

    with col3:
        with st.container(border=True):

            if robotic_average == 0:
                st.metric("Robotic Average", "N/A")
            else:
                st.metric(
                    "Robotic Average",
                    str(robotic_average) + "/5"
                )

    with col4:
        with st.container(border=True):

            if friendly_average == 0:
                st.metric("Friendly Average", "N/A")
            else:
                st.metric(
                    "Friendly Average",
                    str(friendly_average) + "/5"
                )


    if len(st.session_state.ratings) > 0:

        st.divider()

        st.subheader("Average Human-likeness Ratings")

        # Prepare chart data
        chart_data = {
            "Response Mode": [],
            "Average Rating": []
        }

        if robotic_average > 0:

            chart_data["Response Mode"].append("Robotic")
            chart_data["Average Rating"].append(
                robotic_average
            )

        if friendly_average > 0:

            chart_data["Response Mode"].append("Friendly")
            chart_data["Average Rating"].append(
                friendly_average
            )

        st.bar_chart(
            chart_data,
            x="Response Mode",
            y="Average Rating",
            color="#8B5CF6"
        )

        st.caption("Rating scale: 1 to 5")

        # Compare the two averages
        if robotic_average > 0 and friendly_average > 0:

            with st.container(border=True):

                st.subheader("What Do Your Results Show?")

                if friendly_average > robotic_average:

                    st.write(
                        "You rated friendly responses as more "
                        "human-like than robotic responses."
                    )

                elif robotic_average > friendly_average:

                    st.write(
                        "You rated robotic responses as more "
                        "human-like than friendly responses."
                    )

                else:

                    st.write(
                        "You gave both response styles "
                        "the same average rating."
                    )

                st.caption(
                    "These results reflect your personal impressions. "
                    "They are not scientific evidence."
                )

        with st.expander("View Individual Ratings"):

            st.table(st.session_state.ratings)

    else:

        st.info(
            "Send messages and rate the responses "
            "to see your experiment results."
        )


# LEARNING SECTION
with learn_tab:

    st.header("Understanding the ELIZA Effect")

    with st.container(border=True):

        st.subheader("What is the ELIZA Effect?")

        st.write(
            "The ELIZA effect describes the tendency to attribute "
            "human-like understanding to computer programs."
        )

        st.write(
            "This simulator demonstrates how predefined responses "
            "can make a simple chatbot appear conversational."
        )


    st.subheader("How Does the Simulator Work?")

    col1, col2, col3 = st.columns(3)

    with col1:

        with st.container(border=True):

            st.caption("STEP 01")
            st.subheader("Process Input")

            st.write(
                "Python converts the message to lowercase, "
                "removes punctuation and separates the words."
            )

    with col2:

        with st.container(border=True):

            st.caption("STEP 02")
            st.subheader("Find Keywords")

            st.write(
                "A loop searches the dictionary for words "
                "such as happy, sad or nervous."
            )

    with col3:

        with st.container(border=True):

            st.caption("STEP 03")
            st.subheader("Generate Response")

            st.write(
                "The program selects a predefined response "
                "based on the keyword and response mode."
            )


    st.subheader("Explore the Limitations")

    with st.expander("Experiment 1: Response Style"):

        st.write(
            "Enter 'I am happy' in both modes. "
            "Which response feels more human-like?"
        )

    with st.expander("Experiment 2: Negation"):

        st.write(
            "Enter 'I am not happy'. Notice that the chatbot "
            "detects the word happy but does not understand "
            "the word not."
        )

    with st.expander("Experiment 3: Multiple Emotions"):

        st.write(
            "Enter 'I feel happy and sad'. The chatbot "
            "selects the first matching keyword in its dictionary."
        )

    with st.expander("Experiment 4: Unknown Messages"):

        st.write(
            "Enter 'I like pizza'. The chatbot cannot find "
            "a matching keyword and uses its default response."
        )

    st.info(
        "A friendly response does not necessarily mean "
        "that a computer understands the user."
    )


# Footer
st.divider()

st.caption(
    "Beyond the Bot | CISC 121 Individual Project | "
    "Python and Streamlit"
)