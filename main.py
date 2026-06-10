from graph import graph

initial_state = {"user_query": ("Generate YouTube and Instagram content for Kesariya")}

result = graph.invoke(initial_state)

print(result)
