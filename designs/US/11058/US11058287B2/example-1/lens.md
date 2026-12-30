# Stereo endoscope objective, 10 elements, focus from 3.5 to 35 mm

- lens: US11058287B2/example-1
- source: US11058287B2
- example: Example 1, table 1 in text.md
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
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d2 | d4 | d14 | d16 |
|---|---|---|---|---|---|
| 1 | 3.5 | 1.66 | 0.75 | 1.31 | 0.33 |
| 2 | 35 | 0.15 | 2.25 | 0.23 | 1.41 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.88300 / 40.77 | cover glass |
| 2 | infinity | d2 | air |  |
| 3 | infinity | 0.53 | 1.88300 / 40.77 |  |
| 4 | 1.366 | d4 | air | asphere |
| 5 | -4.457 | 0.5 | 1.88300 / 40.77 |  |
| 6 | 3.332 | 1.17 | 1.48749 / 70.24 |  |
| 7 | -2.537 | 0.23 | air |  |
| 8 | -10.043 | 0.91 | 1.48749 / 70.24 |  |
| 9 | -3.543 | 0.09 | air |  |
| 10 | 110.267 | 0.97 | 1.77250 / 49.60 |  |
| 11 | -5.487 | 0.09 | air |  |
| 12 | infinity | 0.08 | air | stop |
| 13 | 3.798 | 0.87 | 1.49700 / 81.61 |  |
| 14 | -13.739 | d14 | air |  |
| 15 | 3.33 | 0.58 | 1.77250 / 49.60 |  |
| 16 | 1.398 | d16 | air |  |
| 17 | 4.7 | 1 | 1.80400 / 46.58 |  |
| 18 | -2.517 | 0.17 | air |  |
| 19 | -3.145 | 0.5 | 1.92286 / 18.90 |  |
| 20 | 3.179 | 1.72 | 1.77250 / 49.60 |  |
| 21 | -4.557 | 0.08 | air |  |
| 22 | infinity | 1.25 | 1.51009 / 63.64 | filter or cover glass |
| 23 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | 0.19 |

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
