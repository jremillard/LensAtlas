# Zoom viewfinder, angular magnification 0.36 to 0.85

- lens: US5257129A/embodiment-3
- source: US5257129A
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd.: the eye looks through it and sees the scene 0.36 to
0.85 times as large as without it. The patent's title is "Real image type variable magnification
viewfinder optical system".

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
| 1 | 0.36 | 32.05 | 8.07 | 14.403 | 9.231 |
| 2 | not given | not given | 4.893 | 9.102 | 17.708 |
| 3 | 0.85 | 14.2 | 4.423 | 1.8 | 25.48 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.3447 | 1 | 1.58362 / 30.37 |  |
| 2 | 4.8808 | d2 | air | asphere |
| 3 | 5.8196 | 2.7938 | 1.4923 / 57.71 | asphere |
| 4 | -24.5888 | 0.2 | air |  |
| 5 | 12.5101 | 1.5 | 1.58362 / 30.37 |  |
| 6 | 5.8819 | d6 | air |  |
| 7 | 13.581 | 2.0134 | 1.4923 / 57.71 | asphere |
| 8 | -20.2297 | d8 | air |  |
| 9 | 30 | 11.5 | 1.4923 / 57.71 |  |
| 10 | infinity | 1.5088 | air |  |
| 11 | 24.1137 | 28 | 1.4923 / 57.71 |  |
| 12 | infinity | 0.7 | air |  |
| 13 | 15.8349 | 2.2744 | 1.4923 / 57.71 | asphere |
| 14 | -31.5918 | 15 | air |  |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.8516E-03 | -1.4519E-05 | -1.7343E-06 |
| 3 | 0 | -7.3449E-04 | -6.4918E-06 | -4.6454E-07 |
| 7 | 0 | -1.5786E-04 | -8.1448E-07 | 4.1679E-08 |
| 13 | 0 | -1.2848E-04 | -4.336E-07 | -8.5149E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.36 |  | 0.006 | printed | Embodiment 3 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.85 |  | 0.0102 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.49 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.06 dioptres of that.
- The spaces d6 and d8 are called d4 and d6 in the table of positions of this embodiment.
- The table was read by an AI from the text of the patent and traced before it was taken.
