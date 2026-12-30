# Zoom viewfinder, angular magnification 0.3 to 0.76

- lens: US5721638A/embodiment-1
- source: US5721638A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.3 to 0.76 times as large as without
it. The patent's title is "Wide-angle variable magnification viewfinder". Prisms are listed as plane
blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.3 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 0.3 | 31.8 | 2.8 | 11.248 | 1 |
| 2 | not given | 15.9 | 4.392 | 2.968 | 7.691 |
| 3 | 0.76 | 11.95 | 2.422 | 1.409 | 11.229 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.528 | 1.2 | 1.492 / 57.4 |  |
| 2 | 11.652 | d2 | air | asphere |
| 3 | -100 | 1.1 | 1.492 / 57.4 | asphere |
| 4 | 10.984 | d4 | air | asphere |
| 5 | 12.964 | 1.74 | 1.73077 / 40.5 | asphere |
| 6 | -10.458 | 0.08 | air |  |
| 7 | -9.25 | 0.08 | 1.84666 / 23.8 |  |
| 8 | 211.6 | 2.23 | 1.48749 / 70.4 |  |
| 9 | -7.04 | d9 | air |  |
| 10 | infinity | 13.8 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.7 | air |  |
| 12 | 8.015 | 2 | 1.492 / 57.4 | asphere |
| 13 | 17.857 | 2.24 | air |  |
| 14 | infinity | 0.68 | 1.5168 / 64.2 |  |
| 15 | infinity | 0 | air |  |
| 16 | infinity | 0.68 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.91 | air |  |
| 18 | infinity | 25.3 | 1.5168 / 64.2 |  |
| 19 | infinity | 1.94 | air |  |
| 20 | 24.9 | 3.2 | 1.56883 / 56 |  |
| 21 | -8.52 | 0.8 | 1.72825 / 28.2 |  |
| 22 | -17.54 | 17.69 | air |  |
| 23 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -25.12696 | -1.257878E-03 | -5.649316E-05 | 0 | 0 |
| 3 | -140 | -4.788486E-03 | 4.715623E-04 | -4.032126E-05 | 1.127703E-06 |
| 4 | -4.641725 | -4.34519E-03 | 4.640355E-04 | -3.182307E-05 | 8.434182E-07 |
| 5 | -29.19821 | 9.407351E-04 | -7.973522E-05 | 3.90565E-06 | -8.93285E-07 |
| 12 | -19.85379 | 2.335661E-03 | -1.035986E-04 | 3.030414E-06 | -6.659352E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.3 |  | 0.0014 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.76 |  | 0.0079 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.31 to -0.01 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 1.70 dioptres of that.
- The light does not come together well at the edge of the picture, and its convergence changes from
  position to position. Probable misprints: the space of 0.08 behind surface 7 (0.85 in the other
  embodiments) and the last term of surface 5 (ten times larger than in the other embodiments). They
  are kept as printed.
- The table was read by a program and not by a person.
