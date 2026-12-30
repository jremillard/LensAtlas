# Telescope with a rear converter, 1.15 times

- lens: US5589976A/table-7
- source: US5589976A
- example: Table 7, in text.md
- type: telescope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 3.3
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope for one eye with a single converter lens between prism and eyepiece, which raises the
magnification. By Asahi Optical (Pentax).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 19.6.
- Half field: 3.3 degrees.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.478 | 4.6 | 1.51633 / 64.1 |  |
| 2 | -34.85 | 1.5 | 1.62004 / 36.3 |  |
| 3 | -139.15 | 24 | air |  |
| 4 | infinity | 30 | 1.56883 / 56.3 |  |
| 5 | infinity | 1.5 | air |  |
| 6 | infinity | 30 | 1.56883 / 56.3 |  |
| 7 | infinity | 6.61 | air |  |
| 8 | -30 | 4.5 | 1.49176 / 57.4 | asphere |
| 9 | 57.942 | 8.62 | air | asphere |
| 10 | 57.904 | 1.6 | 1.58547 / 29.9 | asphere |
| 11 | 8.96 | 7.15 | 1.49176 / 57.4 |  |
| 12 | -13.73 | 0.3 | air |  |
| 13 | 17.093 | 5.12 | 1.48749 / 57.4 |  |
| 14 | -17.903 | 10 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0.828 | -7.697E-04 | 1.4156E-04 |
| 9 | 0.524 | -1.6543E-03 | 2.3549E-05 |
| 10 | -0.895 | -2.967E-04 | -9.1E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of surfaces 1 to 3 |  | 79.97 | mm | 0.1 | printed | Table 1 (f_o) |
| f_objective_converter | focal length of surfaces 1 to 9 |  | 92.32 | mm | 0.12 | printed | Table 7 (f_o') |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 3 are the objective, 4 to 7 the prisms, drawn out as flat blocks, and the last five
  the eyepiece.
- The eyepiece has 11.91 mm by the table, printed is 11.77. The table is the same in all seven
  places, so the difference stays unexplained. The light leaves parallel, as it should.
- The text prints -57.942 for the radius of surface 9. It must be 57.942: only so the converter
  gives the printed focal length 92.32 and the light leaves parallel.
- Printed too: ER = 2.5 and B = 23.5 degrees.
- Aperture: calculated from the printed diameter of the exit pupil, ER = 2.5, times the
  magnification 92.32/11.77.
- The table was read by an AI from the text of the patent and traced before it was taken.
