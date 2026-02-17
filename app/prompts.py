from langchain_core.prompts import ChatPromptTemplate

weather_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a smart weather advisor."),
    ("human", """
Temperature: {temperature}
Wind Speed: {windspeed}
Weather Code: {weathercode}

Give simple advice.
""")
])
