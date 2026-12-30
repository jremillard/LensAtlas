# Zoom viewfinder, angular magnification 0.39 to 0.68

- lens: US6310732B1/example-3
- source: US6310732B1
- example: Example 3, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.39 to 0.68 times as large as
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.398 | 28.9 | 22.037 | 0.596 |
| 2 | 0.694 | 18.9 | 12.535 | 10.098 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.277 | 1.2 | 1.49023 / 57.6 |  |
| 2 | 5.773 | d2 | air | asphere |
| 3 | 20.928 | 6.5 | 1.49023 / 57.6 |  |
| 4 | -12.226 | d4 | air | asphere |
| 5 | -19.644 | 1 | 1.49023 / 57.6 | asphere |
| 6 | 37.641 | 15 | air |  |
| 7 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.43833 | -2.3946E-06 | -3.5215E-06 | 2.4875E-07 | -5.5338E-09 |
| 4 | -0.549576 | 5.9016E-05 | -1.3415E-06 | 2.5966E-08 | -1.5907E-10 |
| 5 | -8.445749 | -1.322E-04 | 4.2543E-06 | -4.9102E-07 | 1.563E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.398 |  | 0.0086 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.694 |  | 0.015 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.28 to -1.20 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.12 dioptres of that.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- The table was read by a program and not by a person.
