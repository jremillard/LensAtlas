# Stereo endoscope objective, 10 elements, focus from 3.4 to 25 mm

- lens: US11058287B2/example-2
- source: US11058287B2
- example: Example 2, table 2 in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, conic
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of a stereo endoscope by Olympus, one of a pair of equal ones. Moving
lenses change the focus, and with it the angle between the two views.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d2 | d4 | d16 | d18 |
|---|---|---|---|---|---|
| 1 | 3.4 | 1.7 | 0.85 | 0.82 | 2.11 |
| 2 | 25 | 0.15 | 2.38 | 2.58 | 0.35 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.88300 / 40.77 | cover glass |
| 2 | infinity | d2 | air |  |
| 3 | infinity | 0.54 | 1.88300 / 40.77 |  |
| 4 | 1.463 | d4 | air | asphere |
| 5 | -33.547 | 0.51 | 1.88300 / 40.77 |  |
| 6 | 3.402 | 1.29 | 1.48749 / 70.24 |  |
| 7 | -2.066 | 0.09 | air |  |
| 8 | -2.639 | 1.71 | 1.43385 / 95.23 |  |
| 9 | -4.327 | 1.49 | air |  |
| 10 | -7.334 | 0.9 | 1.77250 / 49.60 |  |
| 11 | -3.793 | 0.09 | air |  |
| 12 | 9.069 | 0.9 | 1.49700 / 81.61 |  |
| 13 | -2.914 | 0.09 | air |  |
| 14 | infinity | 0.26 | air | stop |
| 15 | -2.267 | 0.6 | 1.77250 / 49.60 |  |
| 16 | -4.841 | d16 | air |  |
| 17 | -7.36 | 0.85 | 1.80400 / 46.58 |  |
| 18 | -3.769 | d18 | air |  |
| 19 | 10.448 | 0.51 | 1.92286 / 18.90 |  |
| 20 | 2.041 | 1.19 | 1.77250 / 49.60 |  |
| 21 | -14.76 | 0.78 | air |  |
| 22 | infinity | 1.27 | 1.51009 / 63.64 | filter or cover glass |
| 23 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | 0.2 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0 | mm | 0.05 | printed | last thickness of the lens table in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- No focal length, F-number or field is printed. The image falls on the printed plane at both object
  distances. The table of the conditions at the end has ratios of group focal lengths: see
  [text.md](../text.md).

## Notes

- The table is for one of the two channels, left and right, that give the depth in the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
