
import ollama
import requests
import random
import string
from datetime import datetime


# =====================================================
# 1. TOOL - CALCULATOR
# =====================================================

def calculator(expression):
    try:
        allowed = "0123456789+-*/().% "

        if not all(c in allowed for c in expression):
            return "Invalid expression"

        return eval(expression)

    except Exception:
        return "Invalid calculation"


# =====================================================
# 2. TOOL - WEATHER
# =====================================================

def weather(city):
    try:
        url = f"https://wttr.in/{city}?format=3"

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        return response.text

    except Exception:
        return "Weather unavailable"


# =====================================================
# 3. TOOL - SEARCH
# =====================================================

def search(query):

    database = {
        "python": "Python is a programming language.",
        "ollama": "Ollama runs LLMs locally.",
        "agent": "AI agents use tools and memory.",
        "rag": "RAG means Retrieval Augmented Generation."
    }

    return database.get(query.lower(), "No result found")


# =====================================================
# 4. TOOL - STUDENT MARKS
# =====================================================

def student_marks(name):

    students = {
        "rahul": 85,
        "john": 90,
        "david": 75,
        "priya": 95
    }

    return students.get(name.lower(), "Student not found")


# =====================================================
# 5. TOOL - TEXT ANALYZER
# =====================================================

def text_analyzer(text):

    words = len(text.split())
    characters = len(text)

    return f"Words: {words}, Characters: {characters}"


# =====================================================
# 6. TOOL - UNIT CONVERTER
# =====================================================

def unit_converter(value, unit):

    conversions = {
        "km": value * 1000,
        "cm": value / 100,
        "mm": value / 1000
    }

    return conversions.get(unit, "Unsupported unit")


# =====================================================
# 7. TOOL - DATE AND TIME
# =====================================================

def date_time():

    return datetime.now().strftime(
        "%d-%m-%Y %I:%M %p"
    )


# =====================================================
# 8. TOOL - PASSWORD GENERATOR
# =====================================================

def password():

    chars = string.ascii_letters + string.digits + "!@#$%"

    return ''.join(
        random.SystemRandom().choices(chars, k=12)
    )


# =====================================================
# 9. TOOL - GENERAL LLM
# =====================================================

def general(question):

    response = ollama.chat(
        model="llama3.2:latest",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response["message"]["content"]


# =====================================================
# 10. MAIN AGENT - DECISION MAKER
# =====================================================

def agent(user_input):

    prompt = f"""
You are an intelligent AI agent.

Choose the correct tool for the user question.

AVAILABLE TOOLS:

calculator
weather
search
student_marks
text_analyzer
unit_converter
date_time
password
general

RULES:

1. Use calculator for mathematical calculations.
2. Use weather for weather questions.
3. Use search ONLY for predefined database searches.
4. Use student_marks for student marks.
5. Use text_analyzer for word and character counts.
6. Use unit_converter for unit conversions.
7. Use date_time for current date and time.
8. Use password for password generation.
9. Use general for general knowledge,
   educational questions and explanations.

IMPORTANT:
- Do not use search for general knowledge.
- Use general for questions about famous people.
- Preserve the original question.
- Return only one tool selection.

RETURN ONLY:
tool_name:parameter

EXAMPLES:

calculator:10+20
weather:Bangalore
search:python
student_marks:rahul
text_analyzer:Python is easy
unit_converter:5 km
date_time:
password:
general:Who is MS Dhoni?

USER QUESTION:
{user_input}
"""

    # LLM DECISION

    response = ollama.chat(
        model="llama3.2:latest",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    decision = response["message"]["content"].strip()

    print("\nLLM Decision:", decision)

    # EXTRACT TOOL AND PARAMETER

    tool, separator, parameter = decision.partition(":")

    tool = tool.strip().lower()
    parameter = parameter.strip()

    if not separator:
        return "Invalid tool selection."

    # =================================================
    # TOOL EXECUTION
    # =================================================

    if tool == "calculator":

        result = calculator(parameter)

    elif tool == "weather":

        result = weather(parameter)

    elif tool == "search":

        result = search(parameter)

    elif tool == "student_marks":

        result = student_marks(parameter)

    elif tool == "text_analyzer":

        result = text_analyzer(parameter)

    elif tool == "unit_converter":

        parts = parameter.split()

        if len(parts) != 2:
            return "Example: 5 km"

        try:
            result = unit_converter(
                float(parts[0]),
                parts[1].lower()
            )
        except ValueError:
            result = "Invalid conversion value"

    elif tool == "date_time":

        result = date_time()

    elif tool == "password":

        result = password()

    elif tool == "general":

        result = general(parameter)

    else:

        result = "No valid tool selected"

    return result


# =====================================================
# 11. RUN AGENT
# =====================================================

print("\n========== AI MULTI-TOOL AGENT STARTED ==========")

while True:

    user = input("\nYou: ")

    if user.lower() == "exit":
        print("Agent stopped.")
        break

    answer = agent(user)

    print("\nAgent:", answer)
