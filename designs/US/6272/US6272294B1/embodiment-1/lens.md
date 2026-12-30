# Viewfinder, angular magnification 0.42

- lens: US6272294B1/embodiment-1
- source: US6272294B1
- example: Embodiment 1, in text.md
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
patent's title is "Real-image finder optical system". Prisms are listed as plane blocks of glass, so
the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.2 mm for
  drawings.
- Half field: 28.82 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.023 | 1.3 | 1.58547 / 29.9 | asphere |
| 2 | 24.051 | 9.5 | air | asphere |
| 3 | 10.471 | 1.7 | 1.49176 / 57.4 | asphere |
| 4 | -9.26 | 7 | air |  |
| 5 | 11.314 | 10.68 | 1.49176 / 57.4 | asphere |
| 6 | infinity | 3.55 | air |  |
| 7 | -15 | 1.8 | 1.49176 / 57.4 |  |
| 8 | -12.402 | 11.8 | air | asphere |
| 9 | 13.451 | 2.5 | 1.49176 / 57.4 | asphere |
| 10 | -24.47 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.483E-03 | -1.144E-06 |
| 2 | 0 | 1.212E-03 | 6.3E-05 |
| 3 | 0 | -5.92E-04 | 1.82E-05 |
| 5 | 0 | -2.09E-04 | 5.97E-06 |
| 8 | 0 | -8.34E-04 | 5.94E-06 |
| 9 | 0 | -2.106E-04 | 1.16E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface | -1.014 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.01 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.02 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Object: the patent does not print the distance. 2000 mm is taken because the light then leaves
  with the printed convergence.
- The table was read by a program and not by a person.
