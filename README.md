[简体中文](README.zh-CN.md)

# Apple Music Downloader · Desktop workflow update

This source release is based on [Mrgu2/gu_music_downloader 1.1.5](https://github.com/Mrgu2/gu_music_downloader). It contains the desktop workflow changes submitted in [upstream PR #5](https://github.com/Mrgu2/gu_music_downloader/pull/5).

## Desktop Workflow v1.1.5-desktop-workflow.2 · Wrapper recovery

After starting a container, the app waits three seconds and checks both ports again. Running services skip this delay. The first playlist URL request runs alone before parallel preparation continues. Early disconnects, connection errors and timeouts trigger up to three retries after 2, 5 and 10 seconds. Empty responses are not retried.

## Changes

| Area | Behavior |
| --- | --- |
| Library organization | Keep the folder structure or save tracks directly to the output directory as `[number]Title-Album-Artist`. Playlists use their original order. Albums use the album track number. Playlist retries and duplicate entries keep their original positions. Embedded album tags are preserved. |
| Artwork | Save cover images as `cover-Album` with the original image extension. A cover with the same filename is replaced. |
| Parallel processing | Track preparation, downloading, and optional conversion can overlap. Download and conversion concurrency can each be set to 1–32, with a default of 8. Changes apply to new tasks. |
| Automatic conversion | Keep the original format or convert to FLAC or MP3 using the existing conversion settings. If **Keep original after conversion** is off, a file newly downloaded by that task is removed only after successful conversion. Failed conversions and previously existing source files are preserved. |
| Tasks and logs | See separate preparation, download, and conversion progress. Logs keep earlier entries and follow new entries only while scrolled to the bottom. The standalone conversion queue also uses the configured conversion concurrency. |

## Run from source

Install [uv](https://docs.astral.sh/uv/getting-started/installation/). Download and extract the source archive from this fork’s [Releases](https://github.com/untimex/gu_music_downloader/releases), then run these commands in the extracted directory:

```sh
uv sync --locked
uv run python -m gamdl.desktop_app
```

Run the test suite with `uv run python -m unittest discover -s tests`. See the [upstream documentation](https://github.com/Mrgu2/gu_music_downloader#readme) for platform-specific requirements and build instructions.

This source release covers the download workflow, conversion scheduling, file organization, and task UI. It follows the upstream [MIT license](LICENSE).
