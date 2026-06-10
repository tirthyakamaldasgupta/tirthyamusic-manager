from models.agent_outputs import MasterAgentOutput
from models.state import MusicState
from models.platform import Platform
from models.agent_name import AgentName


def master_agent(state: MusicState) -> MasterAgentOutput:
    query = state["user_query"].lower()

    platforms: list[Platform] = []

    if "youtube" in query:
        platforms.append(Platform.YOUTUBE)

    if "instagram" in query:
        platforms.append(Platform.INSTAGRAM)

    known_songs = {
        "kesariya": "Kesariya",
        "tum hi ho": "Tum Hi Ho",
        "perfect": "Perfect",
    }

    song_name = None

    for key, value in known_songs.items():
        if key in query:
            song_name = value
            break

    if song_name is None:
        raise ValueError(f"Unable to identify song from query: {state['user_query']}")

    if not platforms:
        raise ValueError(f"No supported platform found in query: {state['user_query']}")

    return {
        "song_name": song_name,
        "platforms": platforms,
        "next_agent": AgentName.SONG_METADATA_RESEARCH,
    }
