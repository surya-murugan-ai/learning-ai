import os
import dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)


# --- Prompt 1 : Extract Information ---
prompt_extract = ChatPromptTemplate.from_template(
    "Extract the technical specifications from the following text: \n\n{text_input}"
)

# --- Prompt 2 : Transform to JSON ---
prompt_transform = ChatPromptTemplate.from_template(
    "Transform the folowing specification into a JSON object with 'cpu', 'memory', and 'storage' as keys: \n\n{specification}"
)


# --- Build the chain using LCEL ---
# The StrOutputParser() converts the LLM's message output to a simple string.
extraction_chain = prompt_extract | llm | StrOutputParser()

#the full chain passes the output of hte extraction chain into the 'specification'
# variable for the transformation prompt.

full_chain = (
    {"specification": extraction_chain}
    | prompt_transform
    | llm
    | StrOutputParser()
)


# --- run the chain ---
input_text = "The new laptop model features a 3.5 GHz octa-core processor, 16GB of RAM, and 1TB NVMe SSD."

# Execute the chain with the input text dictionary
final_result = full_chain.invoke({"text_input": input_text})

print("\n--- Final Result ---")
print(final_result)