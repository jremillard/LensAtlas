# Zoom viewfinder, angular magnification 0.34 to 0.87

- lens: US5410430A/table-1
- source: US5410430A
- example: Table 1, in text.md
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
| 1 | 0.34 | 0.55 | 13.16 | 10.99 |
| 2 | 0.87 | 0.96 | 1.27 | 22.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49176 / 57.4 |  |
| 2 | infinity | d2 | air |  |
| 3 | -28.827 | 1.5 | 1.58547 / 29.9 | asphere |
| 4 | 90.862 | 2.68 | air | asphere |
| 5 | -40.86 | 2.14 | 1.49176 / 57.4 | asphere |
| 6 | 23.508 | d6 | air | asphere |
| 7 | 8.49 | 2.19 | 1.5435 / 54.3 | asphere |
| 8 | -10.83 | 0.22 | air |  |
| 9 | -10.612 | 1.2 | 1.58547 / 29.9 |  |
| 10 | -21.916 | d10 | air | asphere |
| 11 | 7.285 | 1.5 | 1.49176 / 57.4 | asphere |
| 12 | 8.337 | 2.82 | air |  |
| 13 | 8.313 | 2.19 | 1.49176 / 57.4 | asphere |
| 14 | infinity | 6.8 | air |  |
| 15 | infinity | 23 | 1.49176 / 57.4 |  |
| 16 | infinity | 1.5 | air |  |
| 17 | 12.738 | 2.7 | 1.49176 / 57.4 |  |
| 18 | -22.297 | 1.35 | air | asphere |
| 19 | 18.004 | 1.5 | 1.58547 / 29.9 |  |
| 20 | 10.593 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.3304085E-03 | 5.0187403E-05 | -1.0191957E-06 |
| 4 | 0 | 2.0042032E-03 | 6.5821787E-05 | 4.8330579E-06 |
| 5 | 0 | -1.5509821E-04 | 5.2784354E-05 | -7.343966E-07 |
| 6 | 0 | -6.0380727E-04 | 1.0815769E-05 | -9.9348329E-07 |
| 7 | 0 | 4.5866792E-04 | 3.668091E-05 | -7.8931843E-07 |
| 10 | 0 | 7.8514644E-04 | 6.1706389E-05 | -2.318768E-07 |
| 11 | 0 | -7.310713E-06 | 1.4307795E-06 | 0 |
| 13 | 0 | -8.2148229E-04 | 1.3529496E-05 | -5.4305623E-07 |
| 18 | 0 | 1.6076273E-04 | -5.4013387E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.34 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.87 |  | 0.0055 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -1.1 | 1/m | 0.087 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 2000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -1.18 to -1.09 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.05 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- The table was read by a program and not by a person.
