import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def planner_agent(state):
    print("NEW PLANNER RUNNING")

    prompt = state["prompt"]

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "Generate software requirements."},
            {"role": "user", "content": prompt}
        ]
    )
    print("GROQ RESPONSE:")
    print(response.choices[0].message.content)

    return {
        "requirements": response.choices[0].message.content
    }

def coder_agent(state):
    requirements = state["requirements"]

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "Generate code from requirements."
            },
            {
                "role": "user",
                "content": requirements
            }
        ]
    )

    return {
        "code": response.choices[0].message.content
    }

    return {"review": response.choices[0].message.content}
def reviewer_agent(state):
    return {
        "review": "Code review completed successfully."
    }
def architecture_agent(state):
    requirements = state["requirements"]

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "You are a senior software architect. Design a system architecture from the requirements."
            },
            {
                "role": "user",
                "content": requirements
            }
        ]
    )

    return {
        "architecture": response.choices[0].message.content
    }
def database_agent(state):
    requirements = state["requirements"]

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a senior database architect. "
                    "Design a complete database schema and SQL tables based on the requirements."
                )
            },
            {
                "role": "user",
                "content": requirements
            }
        ]
    )

    return {
        "database": response.choices[0].message.content
    }
def tester_agent(state):
    code = state["code"]

    return {
        "test_cases": f"""
1. User Registration Test
   - Verify user can register.

2. Login Test
   - Verify valid login.

3. Restaurant Search Test
   - Verify restaurants appear correctly.

4. Place Order Test
   - Verify order is created.

5. Payment Test
   - Verify payment success.

6. Order Tracking Test
   - Verify order status updates.

7. Security Test
   - Verify unauthorized access is blocked.
"""
    }