# Zoom viewfinder, angular magnification 0.4 to 1.4

- lens: US5815312A/example-3
- source: US5815312A
- example: Example 3, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.4 times as large as without
it. The patent's title is "Real image type finder". Prisms are listed as plane blocks of glass, so
the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4.2 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d4 | d6 | d8 |
|---|---|---|---|---|
| 1 | 0.4 | 14.08 | 0.79 | 1 |
| 2 | not given | 3.89 | 5.49 | 6.48 |
| 3 | 1.4 | 0.79 | 10.48 | 4.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.136 | 1 | 1.58423 / 30.49 |  |
| 2 | 20.519 | 1.51 | air | asphere |
| 3 | 52.297 | 1 | 1.58423 / 30.49 |  |
| 4 | 6.928 | d4 | air | asphere |
| 5 | 7.312 | 3.64 | 1.52542 / 55.78 | asphere |
| 6 | -9.723 | d6 | air |  |
| 7 | -37.525 | 0.99 | 1.58423 / 30.49 | asphere |
| 8 | 7.156 | d8 | air |  |
| 9 | 16.678 | 1.96 | 1.52542 / 55.78 |  |
| 10 | -15.735 | 14 | air |  |
| 11 | 13.146 | 29.5 | 1.52542 / 55.78 |  |
| 12 | infinity | 1.25 | air |  |
| 13 | 14.857 | 2.2 | 1.52542 / 55.78 |  |
| 14 | -42.24 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.6313E-04 | 1.1097E-05 | 2.3735E-07 | 0 |
| 4 | 0 | -9.3547E-04 | -2.0921E-05 | 3.2443E-08 | 0 |
| 5 | 0 | -8.3901E-04 | -5.9683E-06 | -1.4057E-07 | 2.0676E-09 |
| 7 | 0 | 2.9147E-06 | 3.6996E-06 | -6.9614E-07 | 0 |
| 14 | 0 | 6.3147E-05 | 7.4991E-08 | 1.2626E-08 | -2.0455E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.4 |  | 0.055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.4 |  | 0.055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -0.54 to -0.48 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.09 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
