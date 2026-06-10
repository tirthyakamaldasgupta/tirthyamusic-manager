from langgraph.graph import StateGraph, START, END
from models.state import MusicState

from agents.master_agent import master_agent
from agents.song_metadata_research_agent import song_metadata_research_agent
from agents.song_post_content_agent import song_post_content_agent

builder = StateGraph(MusicState)

builder.add_node("master_agent", master_agent)

builder.add_node("song_metadata_research_agent", song_metadata_research_agent)

builder.add_node("song_post_content_agent", song_post_content_agent)

builder.add_edge(START, "master_agent")

builder.add_edge("master_agent", "song_metadata_research_agent")

builder.add_edge("song_metadata_research_agent", "song_post_content_agent")

builder.add_edge("song_post_content_agent", END)

graph = builder.compile()
