# Zoom viewfinder, angular magnification 0.4 to 1.4

- lens: US5815312A/example-4
- source: US5815312A
- example: Example 4, in text.md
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

- Object at a distance of 2500 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4.2 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.4 | 14.55 | 0.8 | 0.74 | 1.03 |
| 2 | not given | 5.5 | 2.17 | 8.42 | 1.03 |
| 3 | 1.4 | 1.8 | 4.03 | 4.09 | 7.21 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.226 | 1 | 1.58423 / 30.49 | asphere |
| 2 | 9.374 | d2 | air |  |
| 3 | 5.936 | 4.15 | 1.52542 / 55.78 | asphere |
| 4 | -10.801 | d4 | air |  |
| 5 | 17.529 | 1 | 1.58423 / 30.49 | asphere |
| 6 | 5.196 | d6 | air |  |
| 7 | 5.914 | 1.23 | 1.52542 / 55.78 | asphere |
| 8 | 6.907 | d8 | air |  |
| 9 | infinity | 13.5 | 1.52542 / 55.78 |  |
| 10 | infinity | 1 | air |  |
| 11 | 13.146 | 29.5 | 1.52542 / 55.78 |  |
| 12 | infinity | 1.25 | air |  |
| 13 | 14.857 | 2.2 | 1.52542 / 55.78 |  |
| 14 | -42.24 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.6816E-06 | -1.938E-05 | 2.5926E-06 | -1.0536E-07 |
| 3 | 0 | -7.4945E-04 | -9.8716E-06 | -5.9624E-07 | 7.2904E-09 |
| 5 | 0 | -9.3827E-04 | -2.8038E-06 | 1.3164E-06 | 0 |
| 7 | 0 | 3.0441E-04 | -2.1674E-05 | 1.84E-07 | 0 |
| 14 | 0 | 6.3147E-05 | 7.4991E-08 | 1.2626E-08 | -2.0455E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.4 |  | 0.055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.4 |  | 0.055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 2500 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -0.66 to -0.53 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.15 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
