from models.agent_outputs import SongMetadataResearchAgentOutput
from models.song_metadata import SongMetadata
from models.state import MusicState


def song_metadata_research_agent(state: MusicState) -> SongMetadataResearchAgentOutput:
    song_name = state.get("song_name")

    if song_name is None:
        raise ValueError("song_name is required")
    
    song_name = song_name.strip().lower()

    metadata_db: dict[str, SongMetadata] = {
        "kesariya": {
            "singer": "Arijit Singh",
            "composer": "Pritam",
            "lyricist": "Amitabh Bhattacharya",
            "movie": "Brahmastra",
            "year": 2022,
            "label": "ABC"
        },
        "tum hi ho": {
            "singer": "Arijit Singh",
            "composer": "Mithoon",
            "lyricist": "Mithoon",
            "movie": "Aashiqui 2",
            "year": 2013,
            "label": "ABC"
        },
        "perfect": {
            "singer": "Ed Sheeran",
            "composer": "Ed Sheeran",
            "lyricist": "Ed Sheeran",
            "movie": "Divide",
            "year": 2017,
            "label": "ABC"
        },
    }

    metadata = metadata_db.get(
        song_name,
        {
            "singer": "Unknown",
            "composer": "Unknown",
            "lyricist": "Unknown",
            "movie": "Unknown",
            "year": 0,
            "label": ""
        },
    )

    return {"song_metadata": metadata}
