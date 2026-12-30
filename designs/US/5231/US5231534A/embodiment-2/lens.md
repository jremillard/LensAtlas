# Zoom viewfinder, angular magnification 0.42 to 0.76

- lens: US5231534A/embodiment-2
- source: US5231534A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd.: the eye looks through it and sees the scene 0.42 to
0.76 times as large as without it. The patent's title is "Real image mode variable magnification
finder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.42 | 26.4 | 3.989 | 3.417 | 1 |
| 2 | not given | not given | 1.916 | 2.717 | 3.773 |
| 3 | 0.76 | 14.1 | 0.933 | 1 | 6.473 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.142 | 1 | 1.58362 / 30.37 |  |
| 2 | 6.701 | d2 | air | asphere |
| 3 | 6.12 | 1.473 | 1.4923 / 57.71 | asphere |
| 4 | -83.914 | d4 | air |  |
| 5 | 16.199 | 4.121 | 1.4923 / 57.71 | asphere |
| 6 | -7.115 | d6 | air |  |
| 7 | -18.562 | 18.4 | 1.4923 / 57.71 |  |
| 8 | infinity | 1 | air |  |
| 9 | 10.446 | 29.257 | 1.4923 / 57.71 |  |
| 10 | infinity | 1.5 | air |  |
| 11 | 10.642 | 4.796 | 1.4923 / 57.71 | asphere |
| 12 | 301.756 | 15 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.1968E-03 | -1.1931E-05 | -7.3834E-06 |
| 3 | 0 | -1.1077E-03 | 5.5752E-05 | -1.5633E-05 |
| 5 | 0 | -1.1892E-03 | -3.0248E-05 | 5.2155E-06 |
| 11 | 0 | -1.2684E-04 | -1.0063E-06 | 5.7479E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.42 |  | 0.006 | printed | Embodiment 2 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.76 |  | 0.00912 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.06 dioptres of that.
- The table was read by an AI from the text of the patent and traced before it was taken.
