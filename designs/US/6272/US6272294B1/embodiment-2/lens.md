# Viewfinder, angular magnification 0.42

- lens: US6272294B1/embodiment-2
- source: US6272294B1
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder: the eye looks through it and sees the scene 0.42 times as large as without it. The
patent's title is "Real-image finder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.3 mm for
  drawings.
- Half field: 28.89 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.98 | 1.3 | 1.58547 / 29.9 | asphere |
| 2 | 7 | 8.81 | air | asphere |
| 3 | 7.256 | 2 | 1.49176 / 57.4 | asphere |
| 4 | -8.775 | 6.6 | air |  |
| 5 | 26.307 | 9.6 | 1.49176 / 57.4 | asphere |
| 6 | infinity | 3 | air |  |
| 7 | 40.4 | 1.9 | 1.49176 / 57.4 |  |
| 8 | -17.256 | 12.92 | air | asphere |
| 9 | 16.027 | 2.4 | 1.49176 / 57.4 | asphere |
| 10 | -21.3 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.2E-04 | -3E-06 | 0 |
| 2 | 0 | -3.95E-04 | 2.8E-05 | 0 |
| 3 | 0 | -9.73E-04 | 3.94E-06 | 0 |
| 5 | 0 | -1.037E-03 | -7E-07 | 0 |
| 8 | 0 | -1.335E-04 | 1.09E-07 | 0 |
| 9 | 0 | -1.434E-04 | 3.27E-07 | 2.27E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface | -1.017 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.02 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.01 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Object: the patent does not print the distance. 2000 mm is taken because the light then leaves
  with the printed convergence.
- The table was read by a program and not by a person.
