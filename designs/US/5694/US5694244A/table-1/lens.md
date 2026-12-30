# Zoom viewfinder, angular magnification 0.44 to 1.37

- lens: US5694244A/table-1
- source: US5694244A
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

A zoom viewfinder: the eye looks through it and sees the scene 0.44 to 1.37 times as large as
without it. The patent's title is "Real-image finder having variable power". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4.1 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d4 | d6 | d8 |
|---|---|---|---|---|
| 1 | 0.44 | 1.52 | 14.98 | 1.5 |
| 2 | 1.37 | 6.95 | 2.39 | 8.65 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.55 | 1.49176 / 57.4 |  |
| 2 | infinity | 1.49 | air |  |
| 3 | 43.3 | 2.5 | 1.49176 / 57.4 |  |
| 4 | -14.39 | d4 | air | asphere |
| 5 | -8.5 | 1.4 | 1.58547 / 29.9 | asphere |
| 6 | 13.11 | d6 | air | asphere |
| 7 | 13.9 | 2.7 | 1.49176 / 57.4 |  |
| 8 | -12.611 | d8 | air | asphere |
| 9 | infinity | 0.2 | 1.49176 / 57.4 |  |
| 10 | infinity | 19.94 | air |  |
| 11 | 20.049 | 2 | 1.6668 / 33 |  |
| 12 | -379.03 | 0.8 | air |  |
| 13 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 14 | infinity | 4.4 | air |  |
| 15 | infinity | 34.14 | 1.80518 / 25.4 |  |
| 16 | infinity | 3.15 | air |  |
| 17 | 18.113 | 2.6 | 1.49176 / 57.4 | asphere |
| 18 | -54.3 | 2 | air |  |
| 19 | infinity | 1.2 | 1.49176 / 57.4 |  |
| 20 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.483E-04 | -3.49E-07 | 0 |
| 5 | 0 | 4.77E-04 | 2.14E-06 | 0 |
| 6 | 0 | -2.167E-04 | 3.2E-06 | 0 |
| 8 | 0 | 2.525E-04 | 8.42E-07 | 0 |
| 17 | 0 | -3.46E-05 | -9.98E-07 | 1.107E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.44 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.37 |  | 0.0055 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -1 | 1/m | 0.06 | printed | printed with the table |
| fe | focal length of surfaces 13 to 18 |  | 27.95 | mm | 0.11 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -1.04 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.05 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
