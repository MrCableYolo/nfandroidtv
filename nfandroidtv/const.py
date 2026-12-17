"""Constants for the NFAndroidTV integration."""

from enum import StrEnum

DOMAIN: str = "nfandroidtv"
VERSION: str = "1.1.1"
CONF_DURATION = "duration"
CONF_FONTSIZE = "fontsize"
CONF_POSITION = "position"
CONF_TRANSPARENCY = "transparency"
CONF_COLOR = "color"
CONF_INTERRUPT = "interrupt"

DATA_HASS_CONFIG = "nfandroid_hass_config"

DEFAULT_NAME = "Android TV / Fire TV"
DEFAULT_TIMEOUT = 5
SEND_TIMEOUT = 15  # délai d'attente de la réponse de la TV (secondes)

# Téléchargement des médias depuis une URL http/https
URL_DOWNLOAD_TIMEOUT = 20
URL_MAX_SIZE = 10 * 1024 * 1024  # 10 Mo
VIDEO_EXTENSIONS = (".mp4", ".mkv", ".mov", ".avi", ".webm", ".m3u8", ".ts", ".flv", ".mpd")
VIDEO_CONTENT_TYPES = (
    "video/",
    "application/vnd.apple.mpegurl",
    "application/x-mpegurl",
    "application/dash+xml",
)


class NFAndroidTVService(StrEnum):
    """Store keys for Notifications for Android TV / Fire TV services."""

    SEND_MESSAGE = "send_message"


class NFAndroidTVServiceArgument(StrEnum):
    """Store keys for Notifications for Android TV / Fire TV service arguments."""

    TITLE = "title"
    MESSAGE = "message"
    IMAGE = "image"
    IMAGE_URL = "image_url"
    ICON = "icon"
    ICON_URL = "icon_url"
    POSITION = "position"
    DURATION = "duration"
    INTERACTIVE = "interactive"
    BACKGROUND_COLOR = "background_color"
    FONTSIZE = "fontsize"
    TRANSPARENCY = "transparency"


ATTR_DURATION = "duration"
ATTR_FONTSIZE = "fontsize"
ATTR_POSITION = "position"
ATTR_TRANSPARENCY = "transparency"
ATTR_COLOR = "color"
ATTR_BKGCOLOR = "bkgcolor"
ATTR_INTERRUPT = "interrupt"
ATTR_IMAGE = "image"
# Attributes contained in image
ATTR_IMAGE_URL = "url"
ATTR_IMAGE_PATH = "path"
ATTR_IMAGE_USERNAME = "username"
ATTR_IMAGE_PASSWORD = "password"
ATTR_IMAGE_AUTH = "auth"
# Attributes contained in icon
ATTR_ICON_URL = "url"
ATTR_ICON_PATH = "path"
ATTR_ICON_USERNAME = "username"
ATTR_ICON_PASSWORD = "password"
ATTR_ICON_AUTH = "auth"
# Any other value or absence of 'auth' lead to basic authentication being used
ATTR_IMAGE_AUTH_DIGEST = "digest"
ATTR_ICON_AUTH_DIGEST = "digest"
