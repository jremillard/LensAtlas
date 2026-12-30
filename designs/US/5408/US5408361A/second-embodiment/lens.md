# Zoom viewfinder, angular magnification 0.368 to 0.963

- lens: US5408361A/second-embodiment
- source: US5408361A
- example: Second embodiment in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Ricoh Company, Ltd.: the eye looks through it and sees the scene 0.368 to 0.963
times as large as without it. The patent's title is "Focal length transitional method, auxiliary
lens for transiting focal lengths, and lens system and finder having focal length transitional
function".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d6 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 0.368 | 0.263 | 8.287 | 3.58 | 0.67 |
| 2 | 0.963 | 8.287 | 0.263 | 3.58 | 0.67 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.063 | 2.69 | 1.49154 / 57.82 | asphere |
| 2 | -27.373 | d2 | air |  |
| 3 | 14.004 | 1.04 | 1.49154 / 57.82 |  |
| 4 | 4.418 | 2.82 | air | asphere |
| 5 | -4.938 | 1.03 | 1.49154 / 57.82 | asphere |
| 6 | -9.726 | d6 | air |  |
| 7 | 10.101 | 2.13 | 1.49154 / 57.82 |  |
| 8 | -29.529 | d8 | air |  |
| 9 | 17.798 | 2.52 | 1.49154 / 57.82 |  |
| 10 | -13.587 | d10 | air | asphere |
| 11 | infinity | 14.79 | 1.49154 / 57.82 |  |
| 12 | infinity | 4.22 | air |  |
| 13 | 15.957 | 27.5 | 1.49154 / 57.82 | asphere |
| 14 | infinity | 0.3 | air |  |
| 15 | 36.904 | 2.2 | 1.49154 / 57.82 |  |
| 16 | -18.301 | 15 | air |  |
| 17 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -2.049 | -7.25E-05 | -9.19E-07 | 7.03E-10 |
| 4 | -0.18 | -7.21E-05 | 4.01E-06 | 1.91E-06 |
| 5 | -0.518 | -6.29E-05 | 9.17E-05 | 8.11E-07 |
| 10 | 2.328 | 6.13E-04 | 7.96E-06 | 0 |
| 13 | -29.343 | 2.45E-04 | -3.88E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.368 |  | 0.006 | printed | parts 96 to 127 of the text |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.963 |  | 0.011556 | printed | parts 96 to 127 of the text |
| fobj_1 | focal length of the objective | surfaces 1 to 10, position 1 | 7.99 | mm | 0.05 | printed | text behind part 127 |
| fobj_2 | focal length of the objective | surfaces 1 to 10, position 2 | 20.93 | mm | 0.05 | printed | text behind part 127 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye) at the 2 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.10 dioptres of that.
- The index of the last lens is printed as 1.49454 with the Abbe number 57.82. Used here: 1.49154,
  the plastic of all other lenses. With it the light leaves with exactly -1.00 dioptres (with the
  printed index: -0.78).
- K of surface 10 is printed as "2,328". Used here: 2.328.
- The table was read by an AI from the text of the patent and traced before it was taken.
