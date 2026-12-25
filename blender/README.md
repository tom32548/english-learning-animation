# Blender production notes

## First prototype: BALL

The script `lesson_01_ball.py` creates a simple stylized 3D blocking animatic. It is updated for Blender 5.0 and uses PNG image-sequence output:
- a boy teacher and girl learner;
- a colorful ball that gently bounces;
- a small Dalmatian companion;
- teaching text and timeline markers;
- a camera and soft lighting.

This is a **layout and motion prototype**, not the final character-matched video. The simple geometric characters do not yet reproduce the uploaded reference illustration exactly.

## Run it

1. Open Blender.
2. Select the **Scripting** workspace.
3. Click **Open**, choose `blender/lesson_01_ball.py`, then click **Run Script**.
4. Switch to the Layout workspace and press **Numpad 0** for the camera view.
5. Scrub the timeline to preview the gestures and ball bounce.

The timeline is 600 frames at 24 fps (25 seconds). For compatibility with Blender 5.0, the script renders a PNG image sequence into a `ball_lesson` folder beside the .blend file. We will combine the frames and narration into an MP4 in a later step.

## Audio status

The prototype intentionally does not invent or embed a voice recording. To finish the lesson, add a clear English narration track in Blender's Video Sequencer:
- “Look! A ball!”
- “Ball.”
- “Repeat after me.”
- “Ball! … Ball! … Ball!”
- Girl: “Ball!”
- “Very good!”

Leave a short pause after the three models so children can repeat.

## Next production pass

1. Replace the geometric placeholders with the approved boy, girl, and dog designs.
2. Add proper mouth shapes and synchronize them to narration.
3. Add the narration track and render the final MP4 with audio.
4. Check character consistency and pronunciation before publishing.
