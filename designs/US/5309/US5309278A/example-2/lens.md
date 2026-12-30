# Zoom viewfinder, angular magnification 0.35 to 0.51

- lens: US5309278A/example-2
- source: US5309278A
- example: Example 2, in text.md
- type: viewfinder
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.35 to 0.51 times as large as
without it. The patent's title is "Real-image variable magnification finder including a light shield
between two moving lens groups". Prisms are listed as plane blocks of glass, so the light path is
unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 23.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.5 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 0.35 | 31 | 0.55 | 8.45 | 7.62 |
| 2 | 0.41 | not given | 1.61 | 6.07 | 8.94 |
| 3 | 0.52 | 23 | 2.1 | 3.52 | 11 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49176 / 57.4 |  |
| 2 | infinity | d2 | air |  |
| 3 | 93.777 | 1.5 | 1.58547 / 29.9 | asphere |
| 4 | 6.76 | 3.32 | air | asphere |
| 5 | -6.471 | 1.5 | 1.49176 / 57.4 |  |
| 6 | -9.337 | 0.1 | air |  |
| 7 | 59.503 | 1.5 | 1.58547 / 29.9 |  |
| 8 | -305.046 | d8 | air | asphere |
| 9 | 5.631 | 2.18 | 1.5435 / 54.3 | asphere |
| 10 | -7.847 | 0.36 | air |  |
| 11 | -7.402 | 2.1 | 1.58547 / 29.9 |  |
| 12 | -779.225 | d12 | air | asphere |
| 13 | 5.719 | 2.01 | 1.49176 / 57.4 | asphere |
| 14 | 6.068 | 2.32 | air |  |
| 15 | 5.886 | 2.3 | 1.49176 / 57.4 | asphere |
| 16 | infinity | 3.34 | air |  |
| 17 | infinity | 19.8 | 1.49176 / 57.4 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | 13.967 | 2.7 | 1.49176 / 57.4 |  |
| 20 | -18.087 | 0.5 | air | asphere |
| 21 | 10.257 | 1.5 | 1.58547 / 29.9 |  |
| 22 | 8.742 | 9 | air |  |
| 23 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.1720825E-03 | 7.8226062E-05 | -1.8709068E-06 |
| 4 | 0 | 4.9047491E-03 | -6.2741871E-05 | 7.4095626E-05 |
| 8 | 0 | -5.4274263E-04 | -1.2822498E-04 | 1.2490262E-05 |
| 9 | 0 | 2.8204214E-04 | -4.988045E-05 | 8.4861394E-07 |
| 12 | 0 | 1.9233201E-03 | 9.6361351E-05 | -1.033528E-05 |
| 13 | 0 | 4.2123353E-04 | -4.3568062E-06 | 0 |
| 15 | 0 | -2.1919968E-03 | 1.9395481E-05 | -1.3455724E-06 |
| 20 | 0 | 1.0685156E-04 | 7.6527936E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.35 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.41 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.52 |  | 0.012 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1.1 | 1/m | 0.14 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.08 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.16 dioptres of that.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- The place of the eye and the half fields are not in this patent. They are printed in US5410430A,
  embodiment 3, which has the same lens.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with the printed dioptres at every position.
- The table was read by a program and not by a person.
