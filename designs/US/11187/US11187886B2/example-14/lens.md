# Stereo endoscope objective, 12 elements, focus from 11 to 25 mm

- lens: US11187886B2/example-14
- source: US11187886B2
- example: Example 14, table 14 in text.md
- type: endoscope objective
- elements: 12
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
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d9 | d11 |
|---|---|---|---|
| 1 | 25 | 0.14 | 1.08 |
| 2 | 11 | 0.94 | 0.27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.34 | 1.88300 / 40.77 |  |
| 2 | 1.051 | 0.53 | air | asphere |
| 3 | -3.095 | 0.3 | 1.88300 / 40.77 |  |
| 4 | 1.069 | 0.44 | 1.80809 / 22.76 |  |
| 5 | 28.045 | 0.07 | air |  |
| 6 | 2.574 | 0.51 | 1.80809 / 22.76 |  |
| 7 | 1.917 | 0.68 | 1.49700 / 81.55 |  |
| 8 | -1.502 | 0.14 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -3.052 | 0.41 | 1.43875 / 94.66 | asphere |
| 11 | -2.091 | d11 | air | asphere |
| 12 | 3.641 | 0.96 | 1.60311 / 60.60 | asphere |
| 13 | -114.201 | 0.07 | air | asphere |
| 14 | 7.686 | 1.43 | 1.88300 / 40.77 | asphere |
| 15 | 141.743 | 0.27 | 1.92286 / 18.90 |  |
| 16 | 8.493 | 0.63 | air | asphere |
| 17 | 3.494 | 0.41 | 1.84666 / 23.78 |  |
| 18 | 1.953 | 0.41 | air |  |
| 19 | 4.668 | 0.99 | 1.43875 / 94.95 |  |
| 20 | 23.859 | 0.07 | air |  |
| 21 | 2.801 | 1.09 | 1.43875 / 94.95 |  |
| 22 | -3.87 | 0.1 | air | asphere |
| 23 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 24 | infinity | 0.25 | 1.50697 / 63.26 | filter or cover glass |
| 25 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0.606 | 1.28623E-02 | 0 |
| 8 | 0 | -2.91858E-03 | 0 |
| 10 | 0 | 2.02606E-03 | -3.59431E-02 |
| 11 | 0 | 8.54924E-03 | -2.38354E-02 |
| 12 | 0 | -4.06534E-03 | 2.93612E-04 |
| 13 | 0 | -1.75192E-03 | 3.25171E-05 |
| 14 | 0 | 2.78628E-03 | -7.16569E-04 |
| 16 | 0 | 6.3584E-03 | -9.53119E-04 |
| 22 | 0 | 3.93027E-03 | 0 |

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
  patent moves the axis of the front unit (the lenses in front of the stop and the meniscus behind
  it) sideways by 0.61 mm against the axis of the rear unit, which both channels share. Here all
  surfaces stand on one axis, which changes neither the focal length nor the place of the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
