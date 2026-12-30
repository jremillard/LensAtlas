# Zoom viewfinder, angular magnification 0.46 to 1.2

- lens: US4992809A/example-3
- source: US4992809A
- example: Example 3, in text.md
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

| position | half field (deg) | d3 | d5 | d8 |
|---|---|---|---|---|
| 1 | 26.2 | 0.66 | 14.34 | 0.5 |
| 2 | 9.6 | 7.82 | 5.3 | 2.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.021 | 1.5 | 1.80518 / 25.4 | asphere |
| 2 | 13.928 | 3 | 1.618 / 63.4 |  |
| 3 | -234.166 | d3 | air |  |
| 4 | -62.836 | 1.5 | 1.804 / 46.6 |  |
| 5 | 7.549 | d5 | air |  |
| 6 | 7.615 | 1 | 1.72825 / 28.5 |  |
| 7 | 3.82 | 2 | 1.53172 / 48.9 |  |
| 8 | -8.992 | d8 | air |  |
| 9 | -15.156 | 7.5 | 1.51633 / 64.1 |  |
| 10 | -14.842 | 12.23 | air |  |
| 11 | 9.95 | 29.14 | 1.51633 / 64.1 |  |
| 12 | infinity | 0.2 | air |  |
| 13 | 17.428 | 2.5 | 1.53113 / 62.4 | asphere |
| 14 | -25.656 |  | air |  |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 1 | -0.56920582 | 0 |
| 13 | -3.1055168 | -2.8376003E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_4 | 100 divided by the focal length of surfaces 9 to 10 |  | 0.658 | 1/mm | 0.0026 | printed | printed with the table as 100/f4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of 0.01 dioptres (1/m; negative: as from an object in front of
  the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.19 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Aperture: the head of the table prints an exit pupil of 4 mm diameter. Its place, the eye, is not
  printed.
- The table was read by a program and not by a person.
