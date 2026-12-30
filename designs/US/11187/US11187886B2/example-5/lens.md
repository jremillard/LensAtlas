# Stereo endoscope objective, 12 elements, focus from 5 to 15.3 mm

- lens: US11187886B2/example-5
- source: US11187886B2
- example: Example 5, table 5 in text.md
- type: endoscope objective
- elements: 12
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

| position | object distance | d9 | d11 |
|---|---|---|---|
| 1 | 15.3 | 1.12 | 0.03 |
| 2 | 5 | 0.07 | 1.08 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.88300 / 40.77 |  |
| 2 | 0.62 | 0.26 | air | asphere |
| 3 | -2.442 | 0.19 | 1.88300 / 40.77 |  |
| 4 | 0.542 | 0.33 | 1.80809 / 22.76 |  |
| 5 | -3.706 | 0.04 | air |  |
| 6 | 1.628 | 0.28 | 1.80809 / 22.76 |  |
| 7 | 0.899 | 0.42 | 1.43875 / 94.66 |  |
| 8 | -0.696 | 0 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 2.453 | 0.34 | 1.49700 / 81.55 | asphere |
| 11 | 6.137 | d11 | air |  |
| 12 | 2.842 | 0.27 | 1.88300 / 40.77 |  |
| 13 | 5.248 | 0.08 | air |  |
| 14 | 5.239 | 0.49 | 1.88300 / 40.77 |  |
| 15 | 3.218 | 0.21 | 1.92286 / 18.90 |  |
| 16 | 1.929 | 0.23 | air |  |
| 17 | 3.591 | 0.39 | 1.43875 / 94.66 |  |
| 18 | -7.211 | 0.04 | air |  |
| 19 | 1.858 | 0.51 | 1.43875 / 94.66 |  |
| 20 | 10.742 | 0.49 | air |  |
| 21 | 4.236 | 0.54 | 1.88300 / 40.77 | asphere |
| 22 | 7.226 | 0.31 | air |  |
| 23 | infinity | 0.17 | 1.51633 / 64.14 | filter or cover glass |
| 24 | infinity | 0.17 | 1.50697 / 63.26 | filter or cover glass |
| 25 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | 0.667 | 0 |
| 10 | 0 | -4.63216E-03 |
| 21 | 0 | -1.60872E-02 |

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
  patent moves the axis of the front unit (the lenses in front of the stop) sideways by 0.43 mm
  against the axis of the rear unit, which both channels share. Here all surfaces stand on one axis,
  which changes neither the focal length nor the place of the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
