# Beyond the Bot

### An Interactive Learning Simulator Exploring the ELIZA Effect

**Demo Video:** https://drive.google.com/file/d/1_6SSLMfymVL7hRaArowsI0v83mSNUOhi/view?usp=sharing

**Course:** CISC 121  
**Developer:** Nandana Vinodkumar  
**Project Type:** Individual Project

## Project Overview

Beyond the Bot is an interactive learning simulator that demonstrates how a simple computer program can appear to understand human emotions.

I chose this project because I learned about the ELIZA effect in my ARIN 101 class and found it particularly interesting. I was curious about how people can perceive chatbots as understanding or empathetic, even when they are simply following programmed rules.

I wanted to explore this concept further by combining what I learned in ARIN 101 with the Python programming skills I developed in CISC 121.

The application allows users to compare two chatbot response styles, understand how responses are generated, and rate how human-like each response feels. Through this interactive experience, users can explore the difference between appearing to understand someone and actually understanding them.

## Features

- Interactive chatbot interface.
- Two response modes: Robotic and Friendly.
- Keyword detection using Python.
- Step-by-step visualization of how responses are generated.
- Human-likeness rating system using a slider.
- Results dashboard with average ratings and a comparison chart.
- Conversation history.
- Suggested messages for experimentation.
- Educational section explaining the ELIZA effect.
- Reset experiment functionality.
- Custom lavender theme and graphical interface.

## Technologies Used

- Python
- Streamlit
- HTML and CSS for interface styling
- GitHub
- GitHub Codespaces

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nandana-vin/beyond-the-bot.git
```

### 2. Open the project folder

```bash
cd beyond-the-bot
```

### 3. Install the required library

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application should open in your browser. If it does not open automatically, use the local address displayed in the terminal.

## How to Use the Simulator

1. Select either Robotic or Friendly mode from the sidebar.
2. Enter a message in the text box.
3. Click Send Message.
4. Read the chatbot's response.
5. Open the Behind the Scenes section to see how the response was generated.
6. Rate the response from 1 to 5 based on how human-like it feels.
7. Repeat the experiment using the other response mode.
8. Open the Experiment Results tab to compare your ratings.
9. Visit the Learn tab to explore the ELIZA effect and the chatbot's limitations.
10. Click Reset Experiment to start again.

## Example Experiments

| Input | Purpose |
|---|---|
| I am happy about my grades. | Test positive emotion keywords. |
| I am stressed about exams. | Test emotion-related responses. |
| I am not happy. | Explore the chatbot's inability to understand negation. |
| I feel happy and sad. | Explore how the chatbot handles multiple keywords. |
| I like pizza. | Test the default response. |

## How the Program Works

The chatbot uses a dictionary containing keywords and predefined responses. When a user enters a message, the program:

1. Converts the message to lowercase.
2. Removes punctuation.
3. Separates the message into individual words.
4. Uses a loop to search for matching keywords.
5. Selects a response based on the keyword and the chosen response mode.
6. Displays the response to the user.

If no matching keyword is found, the chatbot displays a default response.

The program also stores messages and ratings in lists. It uses these ratings to calculate the average human-likeness score for each response mode.

## Python Programming Concepts

This project uses several programming concepts covered in CISC 121:

- **Functions:** Generate chatbot responses and calculate average ratings.
- **Dictionaries:** Store keywords and predefined responses.
- **Lists:** Store conversation history and ratings.
- **Loops:** Search for keywords and process ratings.
- **Conditional statements:** Select responses and validate user input.
- **String methods:** Process and separate user input.
- **Boolean values:** Prevent duplicate ratings.
- **Arithmetic operations:** Calculate average ratings.

Streamlit session state is used to temporarily store information while the user interacts with the application.

## Lessons Learned

Through this project, I learned how Python can be used to create an interactive application instead of only writing programs that run in a terminal.

I gained a better understanding of how functions, dictionaries, lists and loops can work together in a larger program. I also learned how to use Streamlit to create interactive elements such as buttons, sliders, tabs and charts.

One of the most interesting parts of this project was connecting what I learned about the ELIZA effect in ARIN 101 with programming concepts from CISC 121. Building a simple chatbot helped me better understand how a program can appear conversational without actually understanding what a person is saying.

I also learned about the importance of testing different inputs, handling unexpected responses and making an application easy to use.

## Opportunities

There are several ways I could improve this project in the future:

- Add more keywords and response categories.
- Improve the chatbot's ability to recognize negation.
- Add more chatbot response styles.
- Create a blind experiment where users do not know which response mode they are interacting with.
- Allow users to download their experiment results.
- Save conversation history between sessions.
- Improve the interface for mobile devices.
- Explore how different response styles influence users' perceptions of chatbots.

## Wins

One of my biggest achievements was creating a working interactive application based on a topic that I was genuinely interested in.

I am particularly proud of the Behind the Scenes feature because it allows users to understand how the chatbot generates responses rather than simply receiving an answer.

I am also proud of the results dashboard, which allows users to compare their ratings and observe how different response styles influence their personal impressions.

Another achievement was improving the visual appearance of the application. I wanted to create something that was not only functional but also visually appealing and easy to navigate.

Overall, I am proud that I was able to combine concepts from two different courses into one interactive project.

## Limitations

This chatbot does not use an actual artificial intelligence model. It relies entirely on predefined keywords and responses.

The chatbot cannot understand emotions, sarcasm, negation or the full context of a conversation. If multiple keywords are present, it selects the first matching keyword in its dictionary.

Conversation history and ratings are stored temporarily and may be lost when the application session ends.

The ratings collected by the simulator represent individual impressions and should not be treated as scientific evidence.

## References

- Joseph Weizenbaum (1966). *ELIZA—A Computer Program for the Study of Natural Language Communication Between Man and Machine.* https://doi.org/10.1145/365153.365168
- ARIN 101 course material on the ELIZA effect.
- Streamlit Documentation: https://docs.streamlit.io/
- Python Documentation: https://docs.python.org/3/

---

Developed by Nandana Vinodkumar for the CISC 121 Individual Project.