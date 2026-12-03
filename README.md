# beets-mbuseragent

Sets the User-Agent that beets sends to the MusicBrainz API.

Beets always sends `beets/<version> https://beets.io/` and has no config
option to change it. Some MusicBrainz mirrors only answer clients they know,
so you may need to send a User-Agent that names your own app. MusicBrainz
asks for the form `Name/<version> ( contact-url or contact-email )`.

## Install

Install it into the same Python environment as beets:

```sh
pip install git+https://github.com/dewey/beets-mbuseragent
# or, in a uv project
uv add "beets-mbuseragent @ git+https://github.com/dewey/beets-mbuseragent"
```

Then enable it and set the User-Agent in your beets config:

```yaml
plugins: musicbrainz mbuseragent

mbuseragent:
  user_agent: myapp/1.0 ( https://example.com/contact )
```

`user_agent` has no default. Beets stops with an error if it is missing.

Requires beets 2.14 or newer. The plugin hooks into the MusicBrainz client
in `beetsplug._utils`, which is internal to beets, so a new beets release
may break it.
