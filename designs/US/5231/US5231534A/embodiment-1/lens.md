# Zoom viewfinder, angular magnification 0.45 to 1.14

- lens: US5231534A/embodiment-1
- source: US5231534A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd.: the eye looks through it and sees the scene 0.45 to
1.14 times as large as without it. The patent's title is "Real image mode variable magnification
finder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.45 | 26.2 | 12.296 | 1.782 | 1.957 |
| 2 | not given | not given | 5.823 | 4.643 | 5.569 |
| 3 | 1.14 | 9.9 | 1.851 | 2.961 | 11.223 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.136 | 1 | 1.58362 / 30.37 |  |
| 2 | 13.736 | d2 | air | asphere |
| 3 | 5.61 | 4.175 | 1.4923 / 57.71 | asphere |
| 4 | -43.859 | 1.022 | air |  |
| 5 | 9.818 | 1.293 | 1.58362 / 30.37 |  |
| 6 | 4.925 | d6 | air |  |
| 7 | 6.933 | 1.797 | 1.4923 / 57.71 | asphere |
| 8 | -75.432 | d8 | air |  |
| 9 | -10.84 | 11.412 | 1.4923 / 57.71 |  |
| 10 | -79.78 | 1.92 | air |  |
| 11 | 10.459 | 29.781 | 1.4923 / 57.71 |  |
| 12 | infinity | 0.7 | air |  |
| 13 | 12.684 | 2.078 | 1.4923 / 57.71 | asphere |
| 14 | -54.879 | 15 | air |  |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.448E-04 | -8.142E-06 | 5.918E-07 |
| 3 | 0 | -7.7814E-04 | -5.5677E-06 | -5.3661E-07 |
| 7 | 0 | -2.9784E-04 | 2.074E-06 | -2.1629E-07 |
| 13 | 0 | -7.1782E-05 | -1.463E-06 | 3.1012E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.45 |  | 0.006 | printed | Embodiment 1 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.14 |  | 0.01368 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.19 dioptres of that.
- The table was read by an AI from the text of the patent and traced before it was taken.
