# Zoom viewfinder, angular magnification 0.36 to 0.81

- lens: US5257129A/embodiment-2
- source: US5257129A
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

A zoom viewfinder by Olympus Optical Co., Ltd.: the eye looks through it and sees the scene 0.36 to
0.81 times as large as without it. The patent's title is "Real image type variable magnification
viewfinder optical system".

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
| 1 | 0.36 | 31.7 | 4.833 | 10.047 | 8.93 |
| 2 | not given | not given | 1.833 | 7.203 | 14.775 |
| 3 | 0.81 | 14.2 | 1.2 | 1.908 | 20.703 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.7499 | 1 | 1.58362 / 30.37 |  |
| 2 | 8.3198 | d2 | air | asphere |
| 3 | 5.6779 | 1.5411 | 1.4923 / 57.71 | asphere |
| 4 | 15.031 | d4 | air |  |
| 5 | 15.0642 | 1.6516 | 1.4923 / 57.71 | asphere |
| 6 | -13.6408 | d6 | air |  |
| 7 | 10.8787 | 9.2888 | 1.4923 / 57.71 |  |
| 8 | infinity | 1 | air |  |
| 9 | infinity | 31.7178 | 1.4923 / 57.71 |  |
| 10 | -17.4854 | 1 | air |  |
| 11 | 12.1548 | 4.9248 | 1.4923 / 57.71 | asphere |
| 12 | 18.5321 | 15 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.043E-03 | 2.1201E-05 | -1.2153E-07 |
| 3 | 0 | -2.5267E-03 | 7.1625E-07 | -1.6661E-08 |
| 5 | 0 | -1.8141E-04 | 3.2813E-05 | -2.744E-06 |
| 11 | 0 | -3.5281E-05 | -8.9458E-08 | -1.5212E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.36 |  | 0.006 | printed | Embodiment 2 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.81 |  | 0.00972 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.15 dioptres of that.
- The table was read by an AI from the text of the patent and traced before it was taken.
