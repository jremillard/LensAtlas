# Stereo endoscope objective, 11 elements, focus from 24 to 60 mm

- lens: US11187886B2/example-7
- source: US11187886B2
- example: Example 7, table 7 in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of a stereo endoscope by Olympus. Two front units side by side look through
one common rear unit onto one image sensor. A moving lens sets the focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d13 | d16 |
|---|---|---|---|
| 1 | 60 | 0.46 | 2.28 |
| 2 | 24 | 0.04 | 2.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.76823 / 72.24 | cover glass |
| 2 | infinity | 0.25 | air |  |
| 3 | infinity | 0.41 | 1.88300 / 40.77 |  |
| 4 | 1.053 | 0.62 | air | asphere |
| 5 | 2.557 | 1.06 | 1.80809 / 22.76 |  |
| 6 | -1.268 | 0.24 | 1.89190 / 37.13 |  |
| 7 | -7.864 | 0.08 | air |  |
| 8 | 144.485 | 0.53 | 1.92286 / 18.90 |  |
| 9 | 2.471 | 0.81 | 1.43875 / 94.66 |  |
| 10 | -1.529 | -0.08 | air |  |
| 11 | infinity | 0.65 | air | stop |
| 12 | 16.458 | 0.65 | 1.43875 / 94.66 | asphere |
| 13 | -9.822 | d13 | air |  |
| 14 | 5.64 | 0.49 | 1.89190 / 37.13 |  |
| 15 | -25.417 | 0.24 | 1.80809 / 22.76 |  |
| 16 | 6.854 | d16 | air |  |
| 17 | 14.908 | 0.28 | 1.64250 / 58.37 |  |
| 18 | 5.406 | 0.43 | air |  |
| 19 | -48.644 | 0.65 | 1.43875 / 94.66 |  |
| 20 | -3.852 | 0.21 | air |  |
| 21 | 9.38 | 0.49 | 1.88300 / 40.77 | asphere |
| 22 | -324.542 | 1.83 | air |  |
| 23 | infinity | 0.35 | 1.51633 / 64.14 | filter or cover glass |
| 24 | infinity | 0.3 | 1.50697 / 63.26 | filter or cover glass |
| 25 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | -0.44 | 2.16655E-03 |
| 12 | 0 | -1.62381E-03 |
| 21 | 0 | -1.86843E-03 |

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

- The table is for one of the two channels, left and right, that give the depth in the picture. The
  patent moves the axis of the front unit (the lenses in front of the stop) sideways by 0.98 mm
  against the axis of the rear unit, which both channels share. Here all surfaces stand on one axis,
  which changes neither the focal length nor the place of the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
