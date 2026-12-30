# Zoom viewfinder, angular magnification 0.46 to 1.2

- lens: US4992809A/example-2
- source: US4992809A
- example: Example 2, in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.46 to 1.2 times as large as without
it. The patent's title is "Zoom finder system".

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

| position | half field (deg) | d3 | d7 | d10 |
|---|---|---|---|---|
| 1 | 26.2 | 1.01 | 8.69 | 0.5 |
| 2 | 9.7 | 5.83 | 0.5 | 3.87 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.962 | 1.5 | 1.58547 / 29.9 | asphere |
| 2 | 14.219 | 4.3 | 1.49186 / 57.4 |  |
| 3 | -19.705 | d3 | air | asphere |
| 4 | -11.211 | 1.5 | 1.49186 / 57.4 |  |
| 5 | 3.044 | 1.12 | air | asphere |
| 6 | 5.186 | 2.05 | 1.49186 / 57.4 |  |
| 7 | 13.854 | d7 | air |  |
| 8 | 9.811 | 1.5 | 1.58547 / 29.9 |  |
| 9 | 5 | 2.33 | 1.49186 / 57.4 |  |
| 10 | -6.821 | d10 | air | asphere |
| 11 | -12.597 | 7.5 | 1.49186 / 57.4 |  |
| 12 | -12 | 12.2 | air |  |
| 13 | 10.901 | 2.72 | 1.49186 / 57.4 |  |
| 14 | -106.249 | 17.23 | air |  |
| 15 | 20.627 | 2.5 | 1.49186 / 57.4 | asphere |
| 16 | -17.687 |  | air |  |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 1 | -6.985358 | 0 |
| 3 | -1.3458219 | 5.849292E-07 |
| 5 | -0.87121564 | -3.5108134E-05 |
| 10 | -1.4494918 | 1.8628684E-05 |
| 15 | -0.06695288 | -2.5469236E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_4 | 100 divided by the focal length of surfaces 11 to 12 |  | 0.999 | 1/mm | 0.004 | printed | printed with the table as 100/f4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of 0.02 dioptres (1/m; negative: as from an object in front of
  the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.33 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Aperture: the head of the table prints an exit pupil of 4 mm diameter. Its place, the eye, is not
  printed.
- The table was read by a program and not by a person.
