# Stereo endoscope objective, 11 elements, focus from 7 to 15 mm

- lens: US11187886B2/example-4
- source: US11187886B2
- example: Example 4, table 4 in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere, conic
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
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d18 | d20 |
|---|---|---|---|
| 1 | 15 | 0.67 | 0.29 |
| 2 | 7 | 0.42 | 0.54 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.88300 / 40.77 |  |
| 2 | 0.621 | 0.26 | air | asphere |
| 3 | -2.187 | 0.19 | 1.88300 / 40.77 |  |
| 4 | 0.569 | 0.34 | 1.80809 / 22.76 |  |
| 5 | -3.811 | 0.05 | air |  |
| 6 | 1.571 | 0.23 | 1.80809 / 22.76 |  |
| 7 | 0.91 | 0.43 | 1.43875 / 94.66 |  |
| 8 | -0.71 | 0 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 2.626 | 0.43 | 1.43875 / 94.66 | asphere |
| 11 | 6.625 | 0.03 | air |  |
| 12 | 2.709 | 1.02 | 1.88300 / 40.77 |  |
| 13 | 3.515 | 0.19 | 1.92286 / 18.90 |  |
| 14 | 1.936 | 0.14 | air |  |
| 15 | 3.23 | 0.4 | 1.43875 / 94.66 |  |
| 16 | -3.428 | 0.13 | air |  |
| 17 | 5.168 | 0.43 | 1.49700 / 81.55 |  |
| 18 | -27.961 | d18 | air |  |
| 19 | 5.555 | 0.26 | 1.88300 / 40.77 |  |
| 20 | -49.057 | d20 | air |  |
| 21 | infinity | 0.2 | 1.51633 / 64.14 | filter or cover glass |
| 22 | infinity | 0.15 | 1.50697 / 63.26 | filter or cover glass |
| 23 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | 0.765 | 0 |
| 10 | 0 | -1.30944E-02 |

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
  patent moves the axis of the front unit (the lenses in front of the stop) sideways by 0.42 mm
  against the axis of the rear unit, which both channels share. Here all surfaces stand on one axis,
  which changes neither the focal length nor the place of the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
