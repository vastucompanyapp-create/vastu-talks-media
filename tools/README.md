# Vastu Talks post generator

Brand: purple #6C5CE7, light purple #B9B1FF, dark #1F1D2B, Poppins font, house-with-Vastu-grid logo (logo.svg.txt).
Vastu AI is named **Anayra**. Language: Hinglish. Tone: practical remedies, never fear-based predictions.
Every caption ends with BOTH app links (since 2026-12-23):
  📲 Android: https://play.google.com/store/apps/details?id=com.vastutalks.app
  🍎 iPhone: https://apps.apple.com/in/app/vastutalks/id6845352319
Designs' download pill reads "Download karein · Android & iPhone".
Every design shows "Link caption mein hai ↓".

- `shot.py page.html out.png W H` renders a still (replaces `<span>LOGO</span>` with the logo).
- `film.py page.html out.mp4 W H seconds` films a page that defines `render(t)`; add times after to get stills.
- `sound.py reel|quiz|checklist|myth|tip out.wav` makes the tanpura drone + chimes soundtrack (18 s, 22 s, 23.5 s or 8 s); `sound.py myth` = 21 s; `sound.py countdown` = 22 s; `sound.py quiz20` = 20 s; `sound.py chat21` = 21 s; `sound.py quiz16` = 16 s.
- Carousels (12 pm slot): carousel-quiz-aquarium.html (1080x1350, 6-slide quiz carousel: hook + 3 option slides on Vastu grid + answer checklist with Save + send/end slide). Variant: carousel-quiz-kidsroom.html (kids room direction, answer B West; 3 ✓ + 2 ✕ checklist). Render slide N with `shot.py "carousel-quiz-aquarium.html#N" out.png 1080 1350`, then save .jpg q92.
- Templates: welcome.html (1080x1350 image), do-dont.html (1080x1350 image, Do vs Don't two-column checklist), quiz-image.html (1080x1350 image, A vs B quiz with two compass option cards + bonus tips), tip.html (1080x1080, 8 s loop; variants tip-sofa.html, tip-shop.html, tip-wardrobe.html, tip-kitchen-sink.html, tip-fridge.html — fridge variant: hook visible on frame 0, ends with a one-word comment question box), reel-chat21.html / reel-chat21-movein.html (1080x1920, 21 s chat with Anayra + 3 tips + expert card; sound: chat21), reel.html (1080x1920, 18 s, chat with Anayra), reel-quiz.html (1080x1920, 22 s, quiz with countdown + answer on Vastu grid + tips; sound: quiz), reel-checklist.html (1080x1920, 23.5 s, hook + 5 checks with grid highlight + recap ticks + Anayra card; sound: checklist), reel-myth.html (1080x1920, 21 s, hook + 3 Myth cards that flip to FACT + Anayra card + end card; sound: myth), reel-quiz20.html (1080x1920, 20 s fast quiz for Trial Reels, answer can light two grid cells; sound: quiz20), reel-myth-colours.html (myth variant: flat colours), reel-quiz20-washing.html (quiz20 variant: washing machine, lights NW+SE), reel-checklist-maindoor.html (checklist variant: flat main door; empty zone list dims the grid), reel-countdown-smallflat.html (countdown variant: chhota 1BHK flat), reel-myth-electronics.html (myth variant: TV/WiFi/inverter), reel-quiz16-broom.html (quiz16 variant: jhaadu/broom, lights SW+W, family-group send line), reel-quiz16-guestroom.html (quiz16 variant: guest room NW, lights NW only), reel-quiz16-locker.html (1080x1920, 16 s Trial-Reel quiz: hook fully visible on frame 0, 3 options by 1.6 s with "Comment karo: A, B ya C?" + 3-2-1, answer on grid, 2 tips + send line, end card with loop line "Dobara dekho"; sound: quiz16 — preferred base for new quiz Reels), reel-countdown.html (1080x1920, 22 s, hook + "Galti #3/#2/#1" cards with bina tod-phod fix + Anayra card + end card; sound: countdown).

Media goes in `media/YYYY-MM-DD/`; public URL: https://raw.githubusercontent.com/vastucompanyapp-create/vastu-talks-media/main/<path>
`posted.md` logs what has been posted.
