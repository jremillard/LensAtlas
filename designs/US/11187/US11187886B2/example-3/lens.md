# Stereo endoscope objective, 11 elements, focus from 25 to 59 mm

- lens: US11187886B2/example-3
- source: US11187886B2
- example: Example 3, table 3 in text.md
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

| position | object distance | d20 | d22 |
|---|---|---|---|
| 1 | 59 | 1.3 | 1.41 |
| 2 | 25 | 1.11 | 1.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.76823 / 72.24 | cover glass |
| 2 | infinity | 0.25 | air |  |
| 3 | infinity | 0.42 | 1.88300 / 40.77 |  |
| 4 | 1.173 | 0.56 | air | asphere |
| 5 | 2.84 | 1.05 | 1.80809 / 22.76 |  |
| 6 | -1.364 | 0.33 | 1.88300 / 40.77 |  |
| 7 | -4.945 | 0.08 | air |  |
| 8 | -10.425 | 0.6 | 1.92286 / 18.90 |  |
| 9 | 3.307 | 0.75 | 1.43875 / 94.66 |  |
| 10 | -1.645 | -0.08 | air |  |
| 11 | infinity | 0.67 | air | stop |
| 12 | 4.899 | 0.67 | 1.43875 / 94.66 | asphere |
| 13 | 78.186 | 0.06 | air |  |
| 14 | 5.103 | 1.1 | 1.88300 / 40.77 |  |
| 15 | 27.356 | 0.42 | 1.92286 / 18.90 |  |
| 16 | 5.684 | 0.04 | air |  |
| 17 | 2.98 | 0.73 | 1.43875 / 94.66 |  |
| 18 | 88.05 | 0.08 | air |  |
| 19 | -37.443 | 0.21 | 1.43875 / 94.66 |  |
| 20 | 2.175 | d20 | air |  |
| 21 | 8.594 | 0.92 | 1.88300 / 40.77 | asphere |
| 22 | -9.298 | d22 | air |  |
| 23 | infinity | 0.4 | 1.51633 / 64.14 | filter or cover glass |
| 24 | infinity | 0.27 | 1.50697 / 63.26 | filter or cover glass |
| 25 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | -0.454 | 7.89111E-03 |
| 12 | 0 | -6.62453E-04 |
| 21 | 0 | -3.44876E-03 |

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
  patent moves the axis of the front unit (the lenses in front of the stop) sideways by 1 mm against
  the axis of the rear unit, which both channels share. Here all surfaces stand on one axis, which
  changes neither the focal length nor the place of the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
