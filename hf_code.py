import os
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.messages import SystemMessage,HumanMessage
from dotenv import load_dotenv

load_dotenv()

llm=HuggingFaceEndpoint(repo_id="zai-org/GLM-5.2",task="text-generation",
                        huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")
                        )

model=ChatHuggingFace(llm=llm)
#messages=[HumanMessage(content="what is capital of Andhrapradesh")]
messages=[HumanMessage(content="Who is IPL 2025 winner")]
result=model.invoke(messages)
print(result.content)