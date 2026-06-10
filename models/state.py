from typing import Required, NotRequired, TypedDict

from .song_metadata import SongMetadata
from .agent_name import AgentName
from .platform import Platform


class MusicState(TypedDict):
    user_query: Required[str]
    song_name: NotRequired[str]
    platforms: NotRequired[list[Platform]]
    song_metadata: NotRequired[SongMetadata]
    emotional_hook: NotRequired[str]
    generated_content: NotRequired[dict[Platform, dict[str, str]]]
    next_agent: NotRequired[AgentName | None]
