# Zoom viewfinder, angular magnification 0.46 to 0.62

- lens: US6310732B1/example-2
- source: US6310732B1
- example: Example 2, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.46 to 0.62 times as large as
without it. The patent's title is "Simple power-variable finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.9 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.465 | 28.85 | 12.683 | 0.6 |
| 2 | 0.628 | 20.4 | 8.978 | 4.305 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -89.577 | 2 | 1.49023 / 57.6 |  |
| 2 | 5.768 | d2 | air | asphere |
| 3 | 15.065 | 6 | 1.49023 / 57.6 |  |
| 4 | -8.66 | d4 | air | asphere |
| 5 | -17.063 | 1 | 1.49023 / 57.6 | asphere |
| 6 | 22.996 | 15 | air |  |
| 7 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.724718 | 4.8651E-04 | -2.8571E-05 | 1.9495E-06 | -3.4853E-08 |
| 4 | -1.068956 | 1.4627E-04 | -3.6569E-06 | 5.7491E-08 | -2.9126E-10 |
| 5 | -0.376274 | 2.2629E-04 | -1.3184E-05 | 1.6826E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.465 |  | 0.0085 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.628 |  | 0.0093 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.99 to -0.89 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.27 dioptres of that.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- The table was read by a program and not by a person.
