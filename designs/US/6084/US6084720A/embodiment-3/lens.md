# Zoom viewfinder, angular magnification 0.43 to 1.22

- lens: US6084720A/embodiment-3
- source: US6084720A
- example: Embodiment 3, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.43 to 1.22 times as large as
without it. The patent's title is "Small-sized real image mode zoom finder". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 13.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.433 | 25.95 | 8.19 | 2 | 2.15 |
| 2 | not given | not given | 4.45 | 3.23 | 4.32 |
| 3 | 1.225 | 8.6 | 0.45 | 0.45 | 11.54 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.626 | 0.7 | 1.58423 / 30.49 |  |
| 2 | 7.291 | d2 | air | asphere |
| 3 | 7.667 | 1.53 | 1.49241 / 57.66 | asphere |
| 4 | -19.589 | d4 | air |  |
| 5 | 6.529 | 1.33 | 1.49241 / 57.66 | asphere |
| 6 | 18.7 | d6 | air | asphere |
| 7 | -19.864 | 13 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | 11.539 | 26.9 | 1.52542 / 55.78 |  |
| 10 | infinity | 1.5 | air |  |
| 11 | 12.836 | 2.45 | 1.52542 / 55.78 | asphere |
| 12 | -51.611 | 18.5 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -9.974 | 2.6068E-03 | -2.3924E-04 | 2.6501E-05 | -2.0853E-06 |
| 3 | -1.7356 | 3.2639E-04 | 2.2984E-05 | 6.858E-07 | -1.3606E-06 |
| 5 | -6.9045 | 2.764E-03 | -1.7735E-04 | 1.6551E-05 | 1.9078E-06 |
| 6 | -2.9646 | 5.104E-04 | 7.2434E-06 | -7.5901E-07 | 3.8889E-06 |
| 7 | 18.7601 | 3.6273E-04 | -1.7302E-04 | 1.2017E-05 | 0 |
| 11 | 1.1927 | -1.8483E-04 | 5.8107E-08 | -4.6551E-08 | 2.8071E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.433 |  | 0.0042 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.225 |  | 0.0049 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.73 to -0.56 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.21 dioptres of that.
- Object: The distance of the object is not printed. 3000 mm is taken, the distance that fits the
  other finders of this owner. The convergence changes a little over the zoom at every distance.
- The table was read by a program and not by a person.
