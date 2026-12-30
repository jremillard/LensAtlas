# Telescope with zoom eyepiece, 8 to 20 times

- lens: US6229653B1/embodiment-3
- source: US6229653B1
- example: Table 3, in text.md
- type: telescope
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope for one eye. Three groups of the eyepiece move and change the magnification 2.44 times
while the eye can stay where it is. By Asahi Optical (Pentax).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

| position | d7 | d10 | d13 | d15 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 10.58 | 10.7 | 0.4 | 18.82 | 2.7 |
| 2 | 6.468 | 23.83 | 5.36 | 4.842 | 1.6 |
| 3 | 5.219 | 34.311 | 0.4 | 0.571 | 1.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.2 | 4.8 | 1.51633 / 64.1 |  |
| 2 | -43.195 | 1.8 | 1.62004 / 36.3 |  |
| 3 | -158.49 | 36.168 | air |  |
| 4 | infinity | 34 | 1.56883 / 56.3 |  |
| 5 | infinity | 2 | air |  |
| 6 | infinity | 30 | 1.56883 / 56.3 |  |
| 7 | infinity | d7 | air |  |
| 8 | -11.336 | 2.8 | 1.84666 / 23.8 |  |
| 9 | -7.6 | 1.3 | 1.51633 / 64.1 |  |
| 10 | 17.179 | d10 | air |  |
| 11 | -607.086 | 1.6 | 1.84666 / 23.8 |  |
| 12 | 19.31 | 9.72 | 1.69680 / 55.5 |  |
| 13 | -19.31 | d13 | air |  |
| 14 | 26.266 | 4.9 | 1.49176 / 57.4 | asphere |
| 15 | -50.887 | d15 | air |  |
| 16 | 17.494 | 2.5 | 1.51633 / 64.1 |  |
| 17 | 31.3 | 14.9 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | -3E-05 | 3E-07 | -1.8E-09 | 1.8E-12 | 1.7E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of surfaces 1 to 3 |  | 98.391 | mm | 0.05 | printed | Table 3 (f_o) |
| f_eyepiece_1 | focal length of surfaces 8 to 17 | position 1 | 12.253 | mm | 0.037 | printed | Table 3 (f_e) |
| f_eyepiece_2 | focal length of surfaces 8 to 17 | position 2 | 7.026 | mm | 0.021 | printed | Table 3 (f_e) |
| f_eyepiece_3 | focal length of surfaces 8 to 17 | position 3 | 5.025 | mm | 0.015 | printed | Table 3 (f_e) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 3 are the objective, 4 to 7 the prisms that turn the image upright, drawn out as
  flat blocks, and 8 to 17 the eyepiece.
- The printed eye relief, the distance from the last surface to the eye, is 14.9, 15.1 and 15.1 for
  the three positions. The last thickness is the first of them.
- The magnifications are the ratio of the two focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
