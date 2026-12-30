# Viewfinder, angular magnification 0.7

- lens: US6021002A/embodiment-2
- source: US6021002A
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder: the eye looks through it and sees the scene 0.7 times as large as without it. The
patent's title is "Real-image finder". Prisms are listed as plane blocks of glass, so the light path
is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.1 mm for
  drawings.
- Half field: 11.1 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49176 / 57.4 |  |
| 2 | infinity | 1.4 | air |  |
| 3 | 28.41 | 2.148 | 1.49176 / 57.4 | asphere |
| 4 | -18.025 | 4.095 | air |  |
| 5 | -8.417 | 1.067 | 1.58547 / 29.9 | asphere |
| 6 | 10.997 | 11.799 | air |  |
| 7 | 19.119 | 5.523 | 1.49176 / 57.4 | asphere |
| 8 | -10.325 | 19.843 | air |  |
| 9 | 12.105 | 8.46 | 1.49176 / 57.4 | asphere |
| 10 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 11 | infinity | 7.757 | 1.49176 / 57.4 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 17.3 | 1.49176 / 57.4 |  |
| 14 | infinity | 1.2 | air |  |
| 15 | 25.516 | 1.808 | 1.49176 / 57.4 | asphere |
| 16 | -15.526 | 1.2 | air |  |
| 17 | infinity | 1.5 | 1.49176 / 57.4 |  |
| 18 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -9.9392E-05 | -9.5172E-07 |
| 5 | 0.6227 | 9.0365E-04 | -3.7762E-06 |
| 7 | 0 | -2.7618E-04 | 9.5921E-07 |
| 9 | 0 | -6.9141E-05 | -5.4148E-07 |
| 15 | 0 | -1.1126E-04 | 1.2111E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface | -1 | 1/m | 0.06 | printed | printed with the table |
| fe | focal length of surfaces 7 to 12 |  | 19.92 | mm | 0.08 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.02 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves
  with the printed -1 dioptre.
- The table was read by a program and not by a person.
