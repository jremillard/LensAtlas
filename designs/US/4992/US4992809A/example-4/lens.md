# Zoom viewfinder, angular magnification 0.46 to 1.2

- lens: US4992809A/example-4
- source: US4992809A
- example: Example 4, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.46 to 1.2 times as large as without
it. The patent's title is "Zoom finder system". Prisms are listed as plane blocks of glass, so the
light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.6 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | half field (deg) | d2 | d4 | d7 |
|---|---|---|---|---|
| 1 | 26.2 | 0.44 | 15.56 | 0.5 |
| 2 | 9.6 | 8.11 | 4.63 | 3.76 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.697 | 2.7 | 1.56873 / 63.1 | asphere |
| 2 | -41.744 | d2 | air | asphere |
| 3 | -44.16 | 1.5 | 1.804 / 46.6 |  |
| 4 | 9.779 | d4 | air |  |
| 5 | 14.647 | 1.5 | 1.80518 / 25.4 |  |
| 6 | 5 | 2.3 | 1.66755 / 41.9 |  |
| 7 | -9.961 | d7 | air |  |
| 8 | -14.45 | 7.5 | 1.51633 / 64.1 |  |
| 9 | -14.521 | 14.14 | air |  |
| 10 | 10.668 | 28.46 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.2 | air |  |
| 12 | 21.388 | 2.3 | 1.60311 / 60.7 | asphere |
| 13 | -15.032 | 1.2 | 1.78472 / 25.7 |  |
| 14 | -21.862 |  | air |  |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 1 | -6.5833785 | 0 |
| 2 | -0.045719581 | 2.6579458E-07 |
| 12 | -6.4892742 | -2.4652131E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_4 | 100 divided by the focal length of surfaces 8 to 9 |  | 0.611 | 1/mm | 0.0024 | printed | printed with the table as 100/f4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.01 to 0.00 dioptres (1/m; negative: as from an object in
  front of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.18 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Aperture: the head of the table prints an exit pupil of 4 mm diameter. Its place, the eye, is not
  printed.
- The table was read by a program and not by a person.
