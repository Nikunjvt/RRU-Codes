import os
from dotenv import load_dotenv

os.environ["USER_AGENT"] = "RRU_Codes_LangChain_Demo/1.0"

from langchain_community.document_loaders import WebBaseLoader
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

prompt = PromptTemplate(
    template="""
Answer the question using only the text below.

Question:
{question}

Text:
{text}

Give a short and clear answer.
""",
    input_variables=["question", "text"]
)

parser = StrOutputParser()

url = "https://www.amazon.in/gp/aw/d/B0GK1MTWC1/"

loader = WebBaseLoader(url)
docs = loader.load()

page_text = docs[0].page_content

print("Total characters loaded:", len(page_text))
print("First 500 characters:")
print(page_text[:500])

short_text = page_text[:4000]

chain = prompt | llm | parser

response = chain.invoke({
    "question": "What is the product that we are talking about?",
    "text": short_text
})

print("\nAnswer:")
print(response)