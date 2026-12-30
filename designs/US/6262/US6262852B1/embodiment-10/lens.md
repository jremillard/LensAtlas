# Zoom viewfinder, angular magnification 0.4 to 1.04

- lens: US6262852B1/embodiment-10
- source: US6262852B1
- example: Embodiment 10, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.04 times as large as without
it. The patent's title is "Real image mode finder and camera using the same". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 14.
- Aperture: 5 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 24.9 | 9.3242 | 1.0153 | 0.58 |
| 2 | not given | not given | 4.1425 | 3.4242 | 0.58 |
| 3 | 1.04 | 9 | 0.813 | 7.4741 | 0.58 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.0522 | 0.87 | 1.58423 / 30.49 |  |
| 2 | 10.3391 | d2 | air |  |
| 3 | 6.6134 | 2.65 | 1.52542 / 55.78 | asphere |
| 4 | -8.2008 | d4 | air | asphere |
| 5 | -11.9531 | 0.9 | 1.58423 / 30.49 | asphere |
| 6 | -25.2615 | d6 | air | asphere |
| 7 | infinity | 14.5 | 1.52542 / 55.78 |  |
| 8 | infinity | 2 | air |  |
| 9 | infinity | 0.125 | air |  |
| 10 | 8.8415 | 26.8129 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.7 | air |  |
| 12 | 11.1075 | 2.5 | 1.49241 / 57.66 | asphere |
| 13 | -74.2974 | 16.8 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.1958 | -9.801E-04 | -3.5198E-05 | 3.2868E-06 | -5.4278E-07 |
| 4 | 0.1931 | 3.3183E-04 | -4.3263E-05 | 2.8435E-06 | -3.9112E-07 |
| 5 | 3.7491 | 1.4568E-04 | 3.2824E-04 | -1.1757E-04 | 1.1918E-05 |
| 6 | 4.6721 | -2.1994E-04 | 4.4292E-04 | -1.1339E-04 | 9.8788E-06 |
| 12 | 0 | -1.9469E-04 | 3.281E-06 | -1.4016E-07 | 2.4489E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.0041 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.04 |  | 0.0042 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.51 to -0.49 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.36 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
