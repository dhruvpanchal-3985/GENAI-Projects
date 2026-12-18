#LLM
##TOOL-google search
##AGENT
##MEMORY
##STREAMING
##WEB INTERFACE-streamlit

from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_community.utilities import GoogleSerperAPIWrapper
from langgraph.checkpoint.memory import MemorySaver
import streamlit as st

llm=ChatGroq(model="openai/gpt-oss-120b",streaming=True)
search=GoogleSerperAPIWrapper()
tools=[search.run]

if "memory" not in st.session_state:
    st.session_state.memory=MemorySaver()
    st.session_state.history=[]

agent=create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are a amazing ai agent and can search google as well",
    checkpointer=st.session_state.memory
)
print(st.session_state.memory)
### Building web-interface
st.subheader("Dhruv's ChatBot👉👌💦")

for message in st.session_state.history:
    role=message["role"]
    content=message["content"]
    st.chat_message(role).markdown(content)

querry=st.chat_input("Ask Me Anything ?")
if querry:
    st.chat_message("user").markdown(querry)
    st.session_state.history.append({"role":"user","content":querry})

    res=agent.stream(
        {"messages":[{"role":"user","content":querry}]},
        {"configurable":{"thread_id":"DP_1"}},
        stream_mode="messages"
    )


    ai_container=st.chat_message("ai")
    with ai_container:
        space=st.empty()

        message=""

        for chunk in res:
            message=message+chunk[0].content
            space.write(message)
       
        st.session_state.history.append({"role":"ai","content":message})


 