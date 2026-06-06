from transformers import pipeline

# # Lightweight instruction-following model
# generator = pipeline(
#     # "text-generation",
#     "text2text-generation",
#     model="google/flan-t5-base",
#     device=-1   # cpu
# )
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")


model = genai.GenerativeModel("gemini-2.5-flash")


def explain_decision(summary):

    # -------- SAFETY CHECKS --------
    if summary is None or "decision" not in summary:
        return "There is not enough financial information to explain this decision."

    decision_block = summary.get("decision", {})
    status = decision_block.get("Status")

    prompt = f"""
You are a financial assistant.

Explain the user's decision in exactly 2 simple sentences.

Rules:
- Be clear and friendly
- Do not add new data
- Do not show calculations

Status: {status}
Message: {decision_block.get('Message')}
Impact: {decision_block.get('Impact', 0)}
"""

    # -------- AI GENERATION --------
    try:
        response = model.generate_content(prompt)

        # if Gemini returns empty or weird response
        if not response or not hasattr(response, "text"):
            raise Exception("Empty response from AI")

        text = response.text.strip()

        if len(text) < 10:
            raise Exception("Too short AI output")

        return text

    # -------- FALLBACK (ONLY IF AI FAILS) --------
    except Exception as e:
        print("AI generation failed:", e)

        if status == "SAFE":
            return "This purchase fits within your budget and keeps your finances stable."

        elif status == "Warning":
            return "This purchase may reduce your spending flexibility, so be cautious."

        elif status == "Risky":
            return "This purchase can heavily impact your monthly budget. Consider avoiding it."

        else:
            return "Unable to explain the decision clearly due to missing data."


# def explain_decision(summary):
#     """
#     Uses AI ONLY to explain the decision.
#     Decision logic is NOT handled here.
#     """

#     # -------- SAFETY CHECKS --------
#     if summary is None or "Decision" not in summary:
#         return "There is not enough financial information to explain this decision."

#     # decision_block = summary["decision"]
#     decision_block = summary.get("decision", {})

#     if decision_block.get("Error", False):
#         return decision_block.get("Message", "A financial issue occurred.")

   
#     status = decision_block.get("Status")
#     if status == "SAFE":
#        reason = (
#         "The purchase still leaves enough balance for the remaining days."
#          )
#     elif status == "Warning":
#        reason = (
#         "The purchase reduces spending flexibility for the remaining days."
#       )
#     else:
#       reason = (
#         "The purchase could heavily affect the remaining monthly budget."
#       )
#     context = f"""
# The user's remaining balance is {summary['Balance_left']}.
# The item costs {summary['Item_price']}.
# There are {summary['Days_remaining']} days left in the month.
# The final decision is {decision_block.get('Status')}.
# """
 

# #     prompt = f"""
# # Rewrite this into a friendly 2-sentence explanation.

# # Context:
# # {reason}

# # Status:
# # {status}
# # """
#     prompt = f"""
# Your task is to rewrite this into a friendly 2-sentence explanation




# Use the following format:

# Decision : <summary>

# Context: <{reason}>

# Status:  <{status}>

# """



#     # -------- AI GENERATION --------
#     try:
#         output = generator(
#             prompt,
#             max_new_tokens=60,
#             do_sample=False,
#             repetition_penalty=1.5

#         )

#         text = output[0]["generated_text"].strip()
#         # remove weird repeated spaces/newlines
#         text = " ".join(text.split())



#         # extra safety: limit to 2 sentences
#         # sentences = text.split(".")
#         import re
#         sentences = re.split(r'(?<=[.!?]) +', text)
#         final_text = ".".join(sentences[:2]).strip()
#         if not final_text.endswith("."):
#             final_text += "."

#         return final_text

#     except Exception as e:
#         print("AI generation failed:", e)
#         # -------- FALLBACK (NO AI) --------
#         status = decision_block.get("Status")

#         if status == "SAFE":
#             return (
#                 "This purchase fits within your current daily spending limit. "
#                 "Your remaining balance is sufficient to handle it comfortably."
#             )

#         elif status == "Warning":
#             return (
#                 "This purchase will reduce your daily spending flexibility. "
#                 "You should be cautious with non-essential expenses."
#             )

#         elif status == "Risky":
#             return (
#                 "This purchase would significantly affect your daily budget. "
#                 "Avoiding it will help you stay financially stable."
#             )

#         return "The decision could not be explained clearly due to missing data."



#  # -------- CONTEXT (FACTS ONLY) --------
# #     context = f"""
# # Monthly income: {summary['Monthly_income']}
# # Spent till today: {summary['Spent_till_today']}
# # Balance left: {summary['Balance_left']}
# # Item price: {summary['Item_price']}
# # Days remaining: {summary['Days_remaining']}
# # Daily budget before purchase: {summary['Current_daily_avg']}
# # Daily budget after purchase: {summary['Daily_avg_after_purchasing']}
# # Final decision: {decision_block.get('Decision')}
# # """


# # -------- PROMPT (STRICT) --------
# #     prompt = f"""
# # Task:
# # Explain the decision below in simple, friendly English.

# # Rules:
# # - Do NOT add new information
# # - Do NOT assume what the item is
# # - Do NOT give examples
# # - Write exactly 2 sentences
# # - Be practical and supportive

# # Decision details:
# # {context}
# # """ 