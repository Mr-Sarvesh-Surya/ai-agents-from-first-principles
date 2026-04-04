from agent.agent import Agent
agent=Agent()

#print(agent.generate_with_role("what is meaning of god"))

#print()

#print("-" * 50) 
#print (agent.simple_generate("what is meaning of god "))

#print(agent.generate_structured("explain quantum computing", agent.schema))


# result=agent.decide(
#     user_input= "user wants latest ai news",
#     choices=["search","summarize","respond"]
# )

# # print(result)
# tool_call=agent.request_tool("what is 42*7?")
# print(f"Tool request : {tool_call}")

# if tool_call:
#     result= agent.execute_tool_call(tool_call)
#     print(f"Tool result:{result}")

# response1 = agent.run_with_memory("My name is Alice")
# if response1 and "reply" in response1:
#     print(f"Response 1: {response1['reply']}")

# # Second interaction - recall name
# response2 = agent.run_with_memory("What's my name?")
# if response2 and "reply" in response2:
#     print(f"Response 2: {response2['reply']}")

# print(f"Memory contents: {agent.memory.get_all()}")

# convert a plain text into an atomic action 
step="Write an explanatoin of AI agents "
atomic_action = agent.create_atomic_action(step)
print(f"Step: {step}")
print(f"Atomic action:{atomic_action}")


# Example  with a step from a plan 
plan=agent.create_plan("Creat a tutorial about python ")
if plan and "steps" in plan and plan["steps"]:
    first_step=plan["steps"][0]
    atomic_action_from_plan=agent.create_atomic_action(first_step)
    print(f"\nPlan step:{first_step}")
    print(f"Atomic action from plan step:{atomic_action_from_plan}")

