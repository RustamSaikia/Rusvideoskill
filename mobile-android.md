# Mobile / Android Production Guide

## Execution labels

- `ANDROID-NATIVE`: directly supported in an Android app.
- `MOBILE-WEB`: usable through a mobile browser.
- `CLOUD`: processing runs on a remote service.
- `REMOTE-DESKTOP`: Android controls a desktop session.
- `DESKTOP-REQUIRED`: task is not realistically achievable on the phone alone.
- `HYBRID`: combines multiple modes.

## Practical capability map

| Task | Likely phone mode | Notes |
|---|---|---|
| Research, scripting, prompts, planning | ANDROID-NATIVE / MOBILE-WEB | Good fit for phone workflows |
| Image generation | MOBILE-WEB / CLOUD | Check provider terms and output rights |
| AI video generation | MOBILE-WEB / CLOUD | Long generations may require stable connection |
| Voiceover / TTS | ANDROID-NATIVE / MOBILE-WEB / CLOUD | Check voice and commercial-use terms |
| Basic video editing | ANDROID-NATIVE | App capabilities vary by device and plan |
| Motion graphics | ANDROID-NATIVE / MOBILE-WEB / CLOUD | Complex compositions may be slower |
| 2D animation | ANDROID-NATIVE / MOBILE-WEB | Frame-by-frame work can be time-intensive |
| Advanced 3D modeling / simulation | REMOTE-DESKTOP / DESKTOP-REQUIRED / CLOUD | Do not assume desktop Blender runs natively on Android |
| Roblox Studio authoring | DESKTOP-REQUIRED / REMOTE-DESKTOP | Mobile Roblox app is not a full Studio replacement |
| Gameplay recording | ANDROID-NATIVE | Depends on game and capture permissions |
| Large 4K / multi-scene rendering | CLOUD / DESKTOP-REQUIRED | Use proxies and staged renders |
| Screen recording software tutorials | ANDROID-NATIVE / REMOTE-DESKTOP | Hide secrets, personal data, and notifications |

## Android workflow

1. Create a project folder with short names.
2. Draft script and storyboard in lightweight text formats.
3. Generate or collect assets in manageable batches.
4. Keep a low-resolution preview copy.
5. Edit in short sections.
6. Back up source media before major changes.
7. Export a short test first.
8. Verify the final file plays on the phone.
9. Save captions, thumbnail, and asset manifest alongside the video.

## Suggested project layout

```text
MyVideo/
  brief/
  script/
  storyboard/
  assets/
    images/
    video/
    audio/
    fonts/
    models/
  project/
  previews/
  exports/
  captions/
  rights/
  reports/
```

## Mobile constraints checklist

Before choosing a pipeline, check:
- Free storage and project size
- RAM and device performance
- Battery, heat, and sustained render duration
- Network stability and upload/download cost
- App subscription and export restrictions
- Supported resolution, frame rate, and codecs
- Whether files can be exported and accessed outside the app

## Export defaults

Use MP4 with H.264 video and AAC audio for broad compatibility unless the destination or editing pipeline requires something else. Start with 720p preview; export 1080p when the project and device/service can handle it. Do not promise 4K if the source, app, or renderer cannot produce it.

## When a desktop/cloud step is unavoidable

Explain:
1. Which exact stage needs desktop/cloud compute.
2. Why the phone alone is insufficient.
3. What can still be completed on Android.
4. What file or project needs to be transferred.
5. How the user can review and retrieve the result on the phone.

Never hide a desktop-only dependency.
