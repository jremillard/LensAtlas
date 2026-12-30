# Stereo endoscope objective, 11 elements, focus from 29 to 58 mm

- lens: US11187886B2/example-2
- source: US11187886B2
- example: Example 2, table 2 in text.md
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
| 1 | 58 | 0.23 | 1.75 |
| 2 | 29 | 0.08 | 1.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.76823 / 72.24 | cover glass |
| 2 | infinity | 0.25 | air |  |
| 3 | infinity | 0.41 | 1.88300 / 40.77 |  |
| 4 | 1.161 | 0.62 | air | asphere |
| 5 | 2.873 | 1.07 | 1.80809 / 22.76 |  |
| 6 | -1.366 | 0.25 | 1.89190 / 37.13 |  |
| 7 | -6.751 | 0.08 | air |  |
| 8 | -21.486 | 0.44 | 1.92286 / 18.90 |  |
| 9 | 3.135 | 0.74 | 1.43875 / 94.66 |  |
| 10 | -1.585 | -0.08 | air |  |
| 11 | infinity | 0.66 | air | stop |
| 12 | 3.798 | 0.66 | 1.43875 / 94.66 | asphere |
| 13 | -107.573 | 0.18 | air |  |
| 14 | 4.944 | 1.04 | 1.89190 / 37.13 |  |
| 15 | -16.472 | 0.33 | 1.80809 / 22.76 |  |
| 16 | 5.413 | 0.92 | air |  |
| 17 | -4.454 | 0.29 | 1.64250 / 58.37 |  |
| 18 | 3.497 | 0.21 | air |  |
| 19 | 4.804 | 1.07 | 1.43875 / 94.66 |  |
| 20 | -3.903 | d20 | air |  |
| 21 | 7.48 | 0.53 | 1.88300 / 40.77 | asphere |
| 22 | -15.459 | d22 | air | asphere |
| 23 | infinity | 0.35 | 1.51633 / 64.14 | filter or cover glass |
| 24 | infinity | 0.3 | 1.50697 / 63.26 | filter or cover glass |
| 25 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.339 | -2.74523E-03 | 1.75931E-03 |
| 12 | 0 | -6.06008E-04 | 2.4285E-05 |
| 21 | 0 | -2.20652E-04 | 5.88824E-05 |
| 22 | 0 | 3.28323E-03 | -8.07441E-05 |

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
  patent moves the axis of the front unit (the lenses in front of the stop) sideways by 0.99 mm
  against the axis of the rear unit, which both channels share. Here all surfaces stand on one axis,
  which changes neither the focal length nor the place of the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
