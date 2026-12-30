# Zoom viewfinder, angular magnification 0.34 to 0.87

- lens: US5410430A/table-4
- source: US5410430A
- example: Table 4, in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.34 to 0.87 times as large as
without it. The patent's title is "Variable power view finder". Prisms are listed as plane blocks of
glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.6 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d6 | d10 |
|---|---|---|---|---|
| 1 | 0.34 | 0.55 | 13.34 | 11.25 |
| 2 | 0.87 | 1.06 | 1.28 | 22.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49176 / 57.4 |  |
| 2 | infinity | d2 | air |  |
| 3 | -25.928 | 1.5 | 1.58547 / 29.9 | asphere |
| 4 | 68.658 | 2.76 | air | asphere |
| 5 | -28.629 | 1.81 | 1.49176 / 57.4 | asphere |
| 6 | 38.021 | d6 | air | asphere |
| 7 | 8.925 | 2.22 | 1.49176 / 57.4 | asphere |
| 8 | -9.14 | 0.2 | air |  |
| 9 | -10.421 | 1.2 | 1.58547 / 29.9 |  |
| 10 | -17.657 | d10 | air | asphere |
| 11 | 5.997 | 1.5 | 1.49176 / 57.4 | asphere |
| 12 | 6.421 | 2.83 | air |  |
| 13 | 8.729 | 2.08 | 1.49176 / 57.4 | asphere |
| 14 | infinity | 6.8 | air |  |
| 15 | infinity | 23 | 1.49176 / 57.4 |  |
| 16 | infinity | 1.4 | air |  |
| 17 | 13.023 | 2.7 | 1.49176 / 57.4 |  |
| 18 | -21.122 | 1.7 | air | asphere |
| 19 | 17.719 | 2 | 1.58547 / 29.9 |  |
| 20 | 10.232 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.7051129E-03 | 3.8794797E-05 | -9.1553313E-07 |
| 4 | 0 | 2.4651572E-03 | 5.8617588E-05 | 6.0768468E-06 |
| 5 | 0 | -1.9387819E-04 | 6.2659412E-05 | -1.1950801E-06 |
| 6 | 0 | -6.5345396E-04 | 1.193542E-05 | -9.7281825E-07 |
| 7 | 0 | 2.7172307E-04 | 3.0741844E-05 | -9.6741706E-07 |
| 10 | 0 | 5.4174898E-04 | 5.3299616E-05 | -1.0735978E-06 |
| 11 | 0 | 8.0959032E-06 | -6.6949927E-06 | 0 |
| 13 | 0 | -7.9193576E-04 | 2.4307185E-05 | -1.0043613E-06 |
| 18 | 0 | 1.5199043E-04 | -4.1551814E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.34 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.87 |  | 0.0055 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -1.1 | 1/m | 0.11 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 2000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -1.20 to -1.10 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.04 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- The table was read by a program and not by a person.
