from typing import TypedDict

from .agent_name import AgentName
from .platform import Platform
from .song_metadata import SongMetadata


class MasterAgentOutput(TypedDict):
    song_name: str
    platforms: list[Platform]
    next_agent: AgentName


class SongMetadataResearchAgentOutput(TypedDict):
    song_metadata: SongMetadata


class SongPostContentAgentOutput(TypedDict):
    generated_content: dict[Platform, dict[str, str]]
