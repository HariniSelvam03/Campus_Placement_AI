
from groq import Groq
from backend.vector_store import search_chunks
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Connect to Groq
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# Create chatbot function
def get_ai_response(question):

    # Search relevant information from PDFs
    context = search_chunks(question)

    # Prepare PDF text and source names
    pdf_context = ""
    sources = []

    for item in context:

        pdf_context += (
            f"Source: {item['source']}\n"
            f"Information: {item['text']}\n\n"
        )

        if item["source"] not in sources:
            sources.append(item["source"])

    # Generate AI response
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": f"""You are a helpful Campus Placement AI Assistant.

Your task is to answer student questions using uploaded placement PDFs.

IMPORTANT INSTRUCTIONS:

1. Carefully read all the retrieved PDF information.
2. If the question asks about multiple companies, identify every company mentioned in the retrieved information.
3. Include all available interview dates and times.
4. Do not mix information between different companies.
5. Never invent dates, times, eligibility criteria, or venue details.
6. If information is missing, clearly mention that it is not available in the retrieved PDFs.
7. Use simple English and clear bullet points.
8. Mention the source PDF for each relevant company whenever possible.

UPLOADED PDF INFORMATION:

{pdf_context}
"""
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    answer = response.choices[0].message.content

    # Display source PDF names
    if sources:
        answer += "\n\n**Source PDF(s):**\n"

        for source in sources:
            answer += f"- {source}\n"

    else:
        answer += (
            "\n\n**Source PDF(s):** "
            "No relevant uploaded PDF information was found."
        )

    return answer
