from models.agent_outputs import SongPostContentAgentOutput
from models.state import MusicState
from models.platform import Platform

from utils.template_loader import load_template


def song_post_content_agent(
    state: MusicState,
) -> SongPostContentAgentOutput:
    song_name = state.get("song_name")
    metadata = state.get("song_metadata")
    platforms = state.get("platforms")

    if song_name is None:
        raise ValueError("song_name is required")

    if metadata is None:
        raise ValueError("song_metadata is required")

    if platforms is None:
        raise ValueError("platforms are required")

    generated_content: dict[Platform, dict[str, str]] = {}

    for platform in platforms:
        if platform == Platform.YOUTUBE:
            title_template = load_template(
                "resources/song_post_templates/youtube/title.txt"
            )

            description_template = load_template(
                "resources/song_post_templates/youtube/description.txt"
            )

            title = title_template.format(
                song_name=song_name,
                **metadata,
            )

            description = description_template.format(
                song_name=song_name,
                **metadata,
            )

            generated_content[platform] = {
                "title": title,
                "description": description,
            }
        elif platform == Platform.INSTAGRAM:
            description_template = load_template(
                "resources/song_post_templates/instagram/description.txt"
            )

            description = description_template.format(song_name=song_name, **metadata)

            generated_content[platform] = {"description": description}

    return {"generated_content": generated_content}
