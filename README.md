# Notifications for Android TV / Fire TV: v1.1.0

## What's new

### Send images and videos from a web URL
You can now send an image to your TV straight from an `http://` or `https://` URL.

- **New fields** on `nfandroidtv.send_message`:
  - `image_url`: image shown above the notification text
  - `icon_url`: image shown as the notification icon
- The existing `image` and `icon` fields also accept a web URL as `media_content_id`.
- **Video URLs** (`.mp4`, `.mkv`, `.m3u8`, streams, etc.) are supported: a single frame is extracted with FFmpeg and displayed in the notification.
- Downloads are limited to **10 MB** and **20 seconds**, with clear error messages for invalid URLs, wrong content types, oversized files and failed downloads.
- Using `image` and `image_url` together (or `icon` and `icon_url`) raises a validation error.

```yaml
action: nfandroidtv.send_message
target:
  entity_id: notify.my_tv
data:
  title: Front door
  message: Motion detected
  image_url: "https://example.com/camera/snapshot.jpg"
```

### Versioning
- Added `"version": "1.1.1"` to `manifest.json` (required for custom integrations in Home Assistant).
- The version is exposed as `sw_version` on the device and logged at startup (debug level).

### Fixes
- Legacy `notify.*` service: an `icon` given as a URL string was never sent to the TV. This is now fixed.

## Requirements and limitations
- Video URLs need the [FFmpeg integration](https://www.home-assistant.io/integrations/ffmpeg/) (`ffmpeg:` in `configuration.yaml`). Without it, a clear error is raised.
- The underlying library (`notifications-android-tv==0.1.5`) only accepts still images, so **videos are not played**: only one frame is shown.
- Only `http://` and `https://` URLs are accepted.

## Installation
1. Copy the `nfandroidtv` folder to `/config/custom_components/nfandroidtv/`.
2. Restart Home Assistant.

## Files changed
`manifest.json`, `const.py`, `notify.py`, `services.py`, `services.yaml`, `strings.json`, `__init__.py`
