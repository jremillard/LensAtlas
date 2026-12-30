# Afocal wide angle attachment for a laser projector, 5 times

- lens: US5694180A/appendix
- source: US5694180A
- example: Appendix, in text.md
- type: afocal telescope
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Makes the deflection angle of a laser picture projector about five times as wide without distortion,
so the screen can stand five times as near. A second stage images the picture of the first one.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -665 | 10 | 1.6522 / 33.6 |  |
| 2 | 46 | 8 | 1.6225 / 63.2 |  |
| 3 | -65 | 10 | air |  |
| 4 | 66 | 8 | 1.6225 / 63.2 |  |
| 5 | -489 | 5 | air |  |
| 6 | 31 | 8 | 1.6225 / 63.2 |  |
| 7 | 727 | 15 | 1.6241 / 36.1 |  |
| 8 | 18 | 26 | air |  |
| 9 | 164 | 3 | 1.7343 / 28.5 |  |
| 10 | 20 | 6 | 1.6254 / 56.6 |  |
| 11 | -37 | 0.1 | air |  |
| 12 | 24 | 4 | 1.6225 / 63.2 |  |
| 13 | -156 | 0.1 | air |  |
| 14 | 13 | 3 | 1.6225 / 63.2 |  |
| 15 | 33 | 2 | air |  |
| 16 | -57 | 3 | 1.6241 / 36.1 |  |
| 17 | 8 | 6 | 1.5749 / 57.3 |  |
| 18 | 18 | 10 | air |  |
| 19 | 19 | 7 | 1.5749 / 57.3 |  |
| 20 | -832 | 10 | air |  |
| 21 | 25 | 5 | 1.7343 / 28.5 |  |
| 22 | 104 | 4 | air |  |
| 23 | -17 | 2 | 1.6522 / 33.6 |  |
| 24 | -307 | 12 | air |  |
| 25 | -21 | 2 | 1.5187 / 64.0 |  |
| 26 | -50 | 10 | air |  |
| 27 | -24 | 2 | 1.5187 / 64.0 |  |
| 28 | -40 | 150.0474 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_stage1 | focal length of surfaces 1 to 8 |  | 42.88 | mm | 0.35 | printed | text |
| f_stage2 | focal length of surfaces 9 to 28 |  | 8.42 | mm | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radii are printed in whole millimeters. That is enough for the two printed focal lengths (0.5
  % and 0.2 %), but the light does not leave exactly parallel: the two stages stand about 0.4 mm too
  far apart or too near.
- The laser beams enter at surface 1. The image between the stages lies in the space after surface
  8.
- The table was read by an AI from the text of the patent and traced before it was taken.
