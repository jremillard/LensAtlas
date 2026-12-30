# Zoom telescope or binocular, 6.1 to 11.9 times

- lens: US5140467A/example-2
- source: US5140467A
- example: Example 2, in text.md
- type: telescope
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope for one eye or half of a binocular whose magnification can be changed. By Asahi Optical
(Pentax).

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

| position | d7 | d9 | d14 | half field (deg) |
|---|---|---|---|---|
| 1 | 14.31 | 10.23 | 13.37 | 2.67 |
| 2 | 7.77 | 22.23 | 7.9 | 1.94 |
| 3 | 4.61 | 31.36 | 1.93 | 1.58 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.232 | 4.99 | 1.51633 / 64.1 |  |
| 2 | -36.823 | 1.45 | 1.62004 / 36.3 |  |
| 3 | -116.59 | 25.89 | air |  |
| 4 | infinity | 29.93 | 1.56883 / 56.3 |  |
| 5 | infinity | 1.81 | air |  |
| 6 | infinity | 29.93 | 1.56883 / 56.3 |  |
| 7 | infinity | d7 | air |  |
| 8 | -41.54 | 1.18 | 1.51633 / 64.1 |  |
| 9 | 26.168 | d9 | air |  |
| 10 | 55.235 | 1.18 | 1.80518 / 25.4 |  |
| 11 | 10.857 | 5.62 | 1.71300 / 53.8 |  |
| 12 | -22.194 | 0.36 | air |  |
| 13 | 145.117 | 2.63 | 1.51633 / 64.1 |  |
| 14 | -26.719 | d14 | air |  |
| 15 | 19.391 | 2.36 | 1.51633 / 64.1 |  |
| 16 | 141.943 | 10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective_1 | focal length of surfaces 1 to 9 | position 1 | 100 | mm | 0.3 | printed | Example 2 (f_o) |
| f_eyepiece_1 | focal length of surfaces 10 to 16 | position 1 | 16.45 | mm | 0.066 | printed | Example 2 (f_e) |
| f_objective_2 | focal length of surfaces 1 to 9 | position 2 | 131.84 | mm | 0.396 | printed | Example 2 (f_o) |
| f_eyepiece_2 | focal length of surfaces 10 to 16 | position 2 | 14.68 | mm | 0.059 | printed | Example 2 (f_e) |
| f_objective_3 | focal length of surfaces 1 to 9 | position 3 | 155.83 | mm | 0.467 | printed | Example 2 (f_o) |
| f_eyepiece_3 | focal length of surfaces 10 to 16 | position 3 | 13.14 | mm | 0.053 | printed | Example 2 (f_e) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Light enters parallel and leaves parallel for the eye. The prisms that turn the image upright are
  drawn out as two flat glass blocks. The first nine surfaces are the objective, the rest is the
  eyepiece.
- The text prints d_8 = 1.81. The figures are swapped: with 1.18, the thickness of the other thin
  lens too, all three focal lengths of the objective fit within 0.01 %; with 1.81 all are 1 % short.
- The space d14 in position 2 is printed as 7.09. Used here: 7.90. Only so the printed focal length
  of the eyepiece, 14.68, follows; with 7.09 it is 14.45.
- The table was read by an AI from the text of the patent and traced before it was taken.
