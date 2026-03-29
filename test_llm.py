from agent.agent import Agent
agent=Agent()

#print(agent.generate_with_role("what is meaning of god"))

#print()

#print("-" * 50) 
#print (agent.simple_generate("what is meaning of god "))

#print(agent.generate_structured("explain quantum computing", agent.schema))


result=agent.decide(
    user_input= "user wants latest ai news",
    choices=["search","summarize","respond"]
)

print(result)