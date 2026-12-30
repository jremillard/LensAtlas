# Zoom viewfinder, angular magnification 0.34 to 0.6

- lens: US5550674A/example-3
- source: US5550674A
- example: Example 3, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.34 to 0.6 times as large as without
it. The patent's title is "Real time type viewfinder". Prisms are listed as plane blocks of glass,
so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.8 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d6 |
|---|---|---|---|
| 1 | 0.34 | 15.46 | 11.27 |
| 2 | 0.6 | 8.41 | 18.33 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -81.551 | 1.5 | 1.49176 / 57.4 | asphere |
| 2 | 6.282 | d2 | air | asphere |
| 3 | 9.122 | 2.8 | 1.49176 / 57.4 | asphere |
| 4 | -8.36 | 0.2 | air |  |
| 5 | -8.086 | 1.5 | 1.58547 / 29.9 |  |
| 6 | -12.75 | d6 | air | asphere |
| 7 | 10.093 | 2.5 | 1.49176 / 57.4 | asphere |
| 8 | 16.194 | 3 | air | asphere |
| 9 | 13.393 | 2.5 | 1.49176 / 57.4 |  |
| 10 | infinity | 4 | air |  |
| 11 | infinity | 21.7 | 1.49176 / 57.4 |  |
| 12 | infinity | 1.2 | air |  |
| 13 | 14.833 | 2.6 | 1.49176 / 57.4 | asphere |
| 14 | -15.351 | 1.2 | air |  |
| 15 | -60 | 1.2 | 1.49176 / 57.4 |  |
| 16 | 60 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4.5512E-04 | 1.1691E-05 | -7.3213E-08 |
| 2 | 0 | -1.2734E-03 | 1.306E-05 | 0 |
| 3 | 0 | -1.8468E-04 | 4.5025E-06 | 0 |
| 6 | 0 | 1.6505E-04 | 4.0928E-06 | 0 |
| 7 | 0 | -9.7805E-04 | -6.9494E-05 | 0 |
| 8 | 0 | -1.0771E-03 | -9.046E-05 | 1.8294E-06 |
| 13 | 0 | -1.7061E-04 | 3.6095E-07 | -3.5892E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.34 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.6 |  | 0.055 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -1 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 2000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -1.03 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.01 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
