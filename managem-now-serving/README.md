# ManaGEM — "NOW SERVING" advert (Pain Point #1)

`ManaGEM-NOW-SERVING-45s-16x9.mp4` — 45 seconds, 1920×1080, built from the
"NOW SERVING" script.

## Treatment

An animated diorama with 3D avatars, deliberately different from LEAKS:

- The Contractor (the roofer avatar) and a new Customer avatar were generated
  in the avatar style as "puppet kits" (`stills/`): separate 3D head, torso,
  arm and leg pieces in profile. `src/ad.html` joints those pieces and animates
  them limb by limb: writing, catching the note, foot tapping, watch check,
  slumping, standing, walking out, running with a ladder, shaking hands.
- There is no lip-sync or facial animation, and every pose is in profile.
- The sticky note and the red queue display carry the story. The wall calendar
  counts Day 1 → 9; the clock, plant, cobweb and hold music all decay with it.
- The rewind is real: the same scenes are played backwards at speed with a VHS
  treatment.
- The product beat uses real screenshots of the prototype (`ManaGEM (5).html`):
  Open Enquiries (Not Quoted), New Enquiry (Sales Rep), Quote Templates and the
  interaction form's Follow-up Date. No figures were edited.
- The gem mascot presents the product beat and the avatar crew closes the end
  card, matching LEAKS. The "ding" is the shared sound logo.
- Voice-over: ElevenLabs, voice "ZanB October 2026". Music and effects are
  synthesised in `src/audio.py`.

## Differences from the script

| Script | This cut | Why |
| --- | --- | --- |
| Faceless avatars, AI-generated footage | 3D avatars with faces, animated as jointed puppets | Brief asked for the 3D avatars; no video generation available |
| Rooms and props in the same 3D look | Flat illustrated room, props and bakkie cab | Only the characters were generated |
| Midday bakkie interior | Dusk street through the windscreen | Reuses the LEAKS bakkie frame |
| Enquiry L04/26-131 created in the UI | L04/26-131 appears on the queue display only; the UI shows existing demo rows | Prototype data left untouched |
| "Create Quote" and enquiry "Log Interaction" clicks | Quote Templates list; the Log Debtor Interaction form | Those are the screens reachable in the prototype |
| End card URL | "Book a demo", no URL | Still an open question |

## Re-rendering

```bash
cd src
ffmpeg -i vo.mp3 -ar 44100 -ac 1 vo.wav
python3 audio.py
mkdir frames && node render.js frames
ffmpeg -framerate 30 -i frames/f%05d.jpg -i audio.wav -c:v libx264 -pix_fmt yuv420p -crf 17 -c:a aac -b:a 192k out.mp4
```
