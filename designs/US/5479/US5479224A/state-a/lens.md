# Eyepiece of a helmet display with a turning group, state a, focal length 57.7 mm

- lens: US5479224A/state-a
- source: US5479224A
- example: Data of FIG. 1(a) in text.md
- type: head-mounted display
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -57.707
- wavelength_um: 0.5876
- reading: AI

## Description

A display for a helmet or for the head by Olympus, from the patent "Image display apparatus". Two
relay systems and an eyepiece show a small screen. The second relay is a telescope that can be
turned round by a half turn or a quarter turn. So the picture gets three sizes without being out of
focus, much like the magnification changer of a stereo microscope.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 25.7848 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 306.1083 | 4 | 1.51633 / 64.15 | element 1 |
| 2 | -47.7603 | 1 | air |  |
| 3 | 55.0646 | 4 | 1.51633 / 64.15 | element 2 |
| 4 | -102.8609 | 56.7116 | air |  |
| 5 | 197.9326 | 4 | 1.51633 / 64.15 | element 3 |
| 6 | -27.7873 | 1 | air |  |
| 7 | 28.9316 | 4 | 1.51633 / 64.15 | element 4 |
| 8 | -216.5943 | 1.1773 | air |  |
| 9 | infinity | 6.236 | air |  |
| 10 | 50.6047 | 3 | 1.51633 / 64.15 | element 5 |
| 11 | -196.9942 | 28.6919 | air |  |
| 12 | -8.4168 | 3 | 1.51633 / 64.15 | element 6 |
| 13 | -17.7403 | 3 | air |  |
| 14 | -250.9523 | 3 | 1.51633 / 64.15 | element 7 |
| 15 | -51.3367 | 1.0721 | air |  |
| 16 | infinity | 0.719 | air |  |
| 17 | -247.9685 | 4.4 | 1.51633 / 64.15 | element 8 |
| 18 | -43.1797 | 0.3 | air |  |
| 19 | 41.4108 | 4.2 | 1.61272 / 58.75 | element 9 |
| 20 | 185.3355 | 0.3 | air |  |
| 21 | 21.4474 | 10 | 1.603 / 65.48 | element 10 |
| 22 | -22.0988 | 3 | 1.78472 / 25.68 | element 11 |
| 23 | 104.3221 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | object on the display | 0 | 1/m | 0.05 | printed | text: afocal relay systems, the display is in the focus |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the state of FIG. 1(a), with the turning group reversed. The other states are in the
  folders beside this one.
- The patent prints only the data of state c and says how the other two follow: the seven surfaces
  between 9 and 16 are turned round or taken out.
- The proof of the table: in all three states the light of the display leaves exactly parallel (less
  than 0.001 dioptres).
- The whole system has a focal length of 57.71 mm in this state. The eye stands behind the last
  lens; its distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
