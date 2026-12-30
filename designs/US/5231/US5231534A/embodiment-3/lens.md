# Zoom viewfinder, angular magnification 0.45 to 1.15

- lens: US5231534A/embodiment-3
- source: US5231534A
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd.: the eye looks through it and sees the scene 0.45 to
1.15 times as large as without it. The patent's title is "Real image mode variable magnification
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

| position | angular magnification | half field (deg) | d2 | d6 |
|---|---|---|---|---|
| 1 | 0.45 | 26 | 13.228 | 1 |
| 2 | not given | not given | 5.976 | 5.101 |
| 3 | 1.15 | 10 | 1.72 | 11.252 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.914 | 1 | 1.58362 / 30.37 |  |
| 2 | 16.651 | d2 | air | asphere |
| 3 | -9.054 | 2.811 | 1.4923 / 57.71 |  |
| 4 | -7.694 | 0.1 | air |  |
| 5 | 10.889 | 2.335 | 1.4923 / 57.71 |  |
| 6 | -20.789 | d6 | air | asphere |
| 7 | -49.154 | 30 | 1.4923 / 57.71 |  |
| 8 | infinity | 1 | air |  |
| 9 | 14.378 | 2 | 1.4923 / 57.71 |  |
| 10 | infinity | 18.0904 | air |  |
| 11 | 64.631 | 2.147 | 1.4923 / 57.71 |  |
| 12 | -12.809 | 15 | air | asphere |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.3284E-04 | 2.1273E-05 | -1.675E-06 |
| 6 | 0 | 2.5866E-04 | -1.9639E-06 | 6.3589E-08 |
| 12 | 0 | 1.1251E-04 | 3.1703E-07 | 6.2827E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.45 |  | 0.006 | printed | Embodiment 3 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.15 |  | 0.0138 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.52 to -0.50 dioptres (1/m; negative: as from an object
  in front of the eye) at the 3 positions. One wrong radius would change that by much more, so it
  checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.13 dioptres of that.
- The table was read by an AI from the text of the patent and traced before it was taken.
