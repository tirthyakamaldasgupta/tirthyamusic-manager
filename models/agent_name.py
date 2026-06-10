from enum import Enum


class AgentName(str, Enum):
    MASTER = "master_agent"
    CONTENT_GENERATION = "content_generation_agent"
    SONG_METADATA_RESEARCH = "song_metadata_research_agent"
