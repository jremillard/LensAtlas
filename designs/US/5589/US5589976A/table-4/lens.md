# Telescope with a rear converter, 1.30 times

- lens: US5589976A/table-4
- source: US5589976A
- example: Table 4, in text.md
- type: telescope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 3.2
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
- Entrance pupil diameter 19.5.
- Half field: 3.2 degrees.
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
| 7 | infinity | 8.86 | air |  |
| 8 | -8.277 | 4.5 | 1.49176 / 57.4 | asphere |
| 9 | -100 | 6.76 | air | asphere |
| 10 | 57.904 | 1.6 | 1.58547 / 29.9 | asphere |
| 11 | 8.96 | 7.15 | 1.49176 / 57.4 |  |
| 12 | -13.73 | 0.3 | air |  |
| 13 | 17.093 | 5.12 | 1.48749 / 57.4 |  |
| 14 | -17.903 | 10 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -0.1 | -1.086E-03 | 7.2865E-05 | -1.3566E-06 |
| 9 | 0 | -3.9279E-03 | 1.3837E-04 | -1.7565E-06 |
| 10 | -0.895 | -2.967E-04 | -9.1E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of surfaces 1 to 3 |  | 79.97 | mm | 0.1 | printed | Table 1 (f_o) |
| f_objective_converter | focal length of surfaces 1 to 9 |  | 104.16 | mm | 0.12 | printed | Table 4 (f_o') |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 3 are the objective, 4 to 7 the prisms, drawn out as flat blocks, and the last five
  the eyepiece.
- The eyepiece has 11.91 mm by the table, printed is 11.77. The table is the same in all seven
  places, so the difference stays unexplained. The light leaves parallel, as it should.
- Printed too: ER = 2.2 and B = 24.4 degrees.
- Aperture: calculated from the printed diameter of the exit pupil, ER = 2.2, times the
  magnification 104.16/11.77.
- The table was read by an AI from the text of the patent and traced before it was taken.
