# Zoom viewfinder, angular magnification 0.4 to 1

- lens: US5257129A/embodiment-6
- source: US5257129A
- example: Embodiment 6 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd.: the eye looks through it and sees the scene 0.4 to 1
times as large as without it. The patent's title is "Real image type variable magnification
viewfinder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 13.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 35.4 | 8.4483 | 11.4258 | 1.1276 |
| 2 | not given | not given | 1.7513 | 9.8682 | 9.3819 |
| 3 | 1 | 14.35 | 1.1276 | 1.3531 | 18.5203 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.7554 | 1.091 | 1.58362 / 30.37 |  |
| 2 | 9.0121 | d2 | air | asphere |
| 3 | 8.7828 | 1.636 | 1.4926 / 58.02 | asphere |
| 4 | 15.795 | d4 | air |  |
| 5 | 30.9895 | 3.273 | 1.4926 / 58.02 | asphere |
| 6 | -13.6198 | d6 | air |  |
| 7 | 21.249 | 22.909 | 1.4926 / 58.02 |  |
| 8 | infinity | 1 | air |  |
| 9 | 20.9916 | 29.982 | 1.4926 / 58.02 |  |
| 10 | infinity | 2 | air |  |
| 11 | 26.7114 | 3.5 | 1.4926 / 58.02 |  |
| 12 | -21.4568 | 15 | air | asphere |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -4.8468E-05 | -4.0233E-06 |
| 3 | 0 | -4.7659E-05 | -1.1819E-06 |
| 5 | 0 | -8.5905E-05 | -2.1851E-07 |
| 12 | 0 | -4.8196E-05 | -9.2939E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.006 | printed | Embodiment 6 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1 |  | 0.012 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.22 dioptres of that.
- The distance of the object is not printed. 3000 mm is taken because the light then leaves with
  nearly the same convergence at every position.
- The table was read by an AI from the text of the patent and traced before it was taken.
