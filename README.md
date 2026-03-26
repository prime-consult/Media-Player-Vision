# Media Player Vision

Desktop media player for synchronized show playback with VSA.

## Status

Core VLC dual-display playback in progress.

## Sync

Use Sync Param to apply a constant offset (seconds) between video and VSA tone timing.

## Playlist

Drag and drop rows to reorder cues. Right-click to add or remove items.

## Transport

Play, pause, and stop control both VLC players and active VSA projects.

## Packaging

Build with `pyinstaller app.spec` after installing VLC.

## Notes

Tone detection requires a VB-Cable input device named with CABLE.

Secondary monitors are preferred for the fullscreen external canvas when available.

Use Set Placeholder to choose an idle image for the preview pane.
