# Zoom viewfinder, angular magnification 0.5 to 1.65

- lens: US4992809A/example-7
- source: US4992809A
- example: Example 7, in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.5 to 1.65 times as large as without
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4.9 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | half field (deg) | d3 | d7 | d9 |
|---|---|---|---|---|
| 1 | 26.1 | 1.2 | 8.65 | 0.5 |
| 2 | 7.3 | 9.37 | 1.4 | 3.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.714 | 1.5 | 1.59551 / 39.2 | asphere |
| 2 | 11.956 | 6.34 | 1.48749 / 70.2 |  |
| 3 | -89.387 | d3 | air |  |
| 4 | -12.566 | 1.5 | 1.49186 / 57.4 |  |
| 5 | 2.509 | 1.3 | air | asphere |
| 6 | 4.736 | 1.5 | 1.7495 / 35.3 |  |
| 7 | 8.086 | d7 | air |  |
| 8 | 10.584 | 3.79 | 1.48749 / 70.2 |  |
| 9 | -14.083 | d9 | air |  |
| 10 | 10.993 | 8 | 1.49186 / 57.4 | asphere |
| 11 | 20.861 | 9.3 | air |  |
| 12 | 9.06 | 32 | 1.49186 / 57.4 |  |
| 13 | -16.589 | 1 | air |  |
| 14 | 11.851 | 3.5 | 1.60738 / 56.8 |  |
| 15 | -12.844 | 1 | 1.78472 / 25.7 |  |
| 16 | 32.188 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.14472544 | -1.6837054E-05 | 0 | -8.313888E-10 |
| 5 | -0.71060213 | 0 | -9.8383473E-05 | 0 |
| 10 | -4.0427126 | 0 | -1.7941402E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_4 | 100 divided by the focal length of surfaces 10 to 11 |  | 2.682 | 1/mm | 0.011 | printed | printed with the table as 100/f4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of 0.00 to 0.04 dioptres (1/m; negative: as from an object in
  front of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.15 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Aperture: the head of the table prints an exit pupil of 4 mm diameter. Its place, the eye, is not
  printed.
- The table was read by a program and not by a person.
