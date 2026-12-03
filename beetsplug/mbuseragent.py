"""Beets plugin that sets the User-Agent beets sends to the MusicBrainz API.

Beets has no config option for it. Some mirrors only answer clients they
know, so we need to send our own name instead of the beets default.
"""

from beets.plugins import BeetsPlugin
from beetsplug._utils.musicbrainz import MusicBrainzAPI


class MBUserAgentPlugin(BeetsPlugin):
    def __init__(self):
        super().__init__()
        user_agent = self.config["user_agent"].as_str()
        create_session = MusicBrainzAPI.create_session

        def create_session_with_user_agent(api):
            session = create_session(api)
            session.headers["User-Agent"] = user_agent
            return session

        MusicBrainzAPI.create_session = create_session_with_user_agent
