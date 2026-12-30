# Telescope with zoom eyepiece, 8 to 20 times

- lens: US6229653B1/embodiment-1
- source: US6229653B1
- example: Table 1, in text.md
- type: telescope
- elements: 10
- surfaces: sphere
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

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

| position | d7 | d10 | d13 | d15 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 10.66 | 10.51 | 0.4 | 18.87 | 2.6 |
| 2 | 6.55 | 23.746 | 4.506 | 5.638 | 1.6 |
| 3 | 5.238 | 34.112 | 0.4 | 0.69 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.2 | 4.8 | 1.51633 / 64.1 |  |
| 2 | -43.195 | 1.8 | 1.62004 / 36.3 |  |
| 3 | -158.49 | 36.17 | air |  |
| 4 | infinity | 34 | 1.56883 / 56.3 |  |
| 5 | infinity | 2 | air |  |
| 6 | infinity | 30 | 1.56883 / 56.3 |  |
| 7 | infinity | d7 | air |  |
| 8 | -11.336 | 2.8 | 1.84666 / 23.8 |  |
| 9 | -7.6 | 1.3 | 1.51633 / 64.1 |  |
| 10 | 17.179 | d10 | air |  |
| 11 | -430.16 | 1.6 | 1.84666 / 23.8 |  |
| 12 | 18.768 | 9.9 | 1.69680 / 55.5 |  |
| 13 | -18.768 | d13 | air |  |
| 14 | 34.7 | 4.26 | 1.60311 / 60.7 |  |
| 15 | -60.5 | d15 | air |  |
| 16 | 17.494 | 2.5 | 1.51633 / 64.1 |  |
| 17 | 31.3 | 13.7 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of surfaces 1 to 3 |  | 98.391 | mm | 0.05 | printed | Table 1 (f_o) |
| f_eyepiece_1 | focal length of surfaces 8 to 17 | position 1 | 12.258 | mm | 0.037 | printed | Table 1 (f_e) |
| f_eyepiece_2 | focal length of surfaces 8 to 17 | position 2 | 7.018 | mm | 0.021 | printed | Table 1 (f_e) |
| f_eyepiece_3 | focal length of surfaces 8 to 17 | position 3 | 5.021 | mm | 0.015 | printed | Table 1 (f_e) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 3 are the objective, 4 to 7 the prisms that turn the image upright, drawn out as
  flat blocks, and 8 to 17 the eyepiece.
- The printed eye relief, the distance from the last surface to the eye, is 13.7, 14.1 and 14.8 for
  the three positions. The last thickness is the first of them.
- The magnifications are the ratio of the two focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
