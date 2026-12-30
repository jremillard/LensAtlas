# Zoom viewfinder, angular magnification 0.35 to 1.31

- lens: US5257129A/embodiment-11
- source: US5257129A
- example: Embodiment 11 in text.md
- type: viewfinder
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd.: the eye looks through it and sees the scene 0.35 to
1.31 times as large as without it. The patent's title is "Real image type variable magnification
viewfinder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 24.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.35 | 30.05 | 21.2657 | 1.5 | 3.3861 |
| 2 | not given | not given | 8.6662 | 7.9107 | 9.5749 |
| 3 | 1.31 | 8.4 | 1.5 | 1.4994 | 23.1524 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.3975 | 1 | 1.58362 / 30.37 |  |
| 2 | 16.2878 | d2 | air | asphere |
| 3 | 5.8117 | 3.3 | 1.49241 / 57.66 | asphere |
| 4 | -95.7654 | 0.3 | air |  |
| 5 | 13.5066 | 1.505 | 1.58362 / 30.37 |  |
| 6 | 5.2183 | d6 | air |  |
| 7 | 11.5788 | 1.907 | 1.49241 / 57.66 | asphere |
| 8 | 159.4279 | d8 | air |  |
| 9 | 12.2271 | 9.019 | 1.49241 / 57.66 |  |
| 10 | 68.459 | 1.5 | air |  |
| 11 | 146.363 | 27.227 | 1.49241 / 57.66 |  |
| 12 | -30.937 | 0.3 | air |  |
| 13 | 8.2425 | 5 | 1.49241 / 57.66 |  |
| 14 | -38.6987 | 0.109 | air | asphere |
| 15 | 5.4707 | 3.741 | 1.49241 / 57.66 |  |
| 16 | 11.2327 | 0.888 | air |  |
| 17 | -28.4658 | 1.5 | 1.80518 / 25.43 |  |
| 18 | 3.0718 | 1 | air |  |
| 19 | 10.9769 | 8.889 | 1.49241 / 57.66 |  |
| 20 | -4.9 | 14.294 | air |  |
| 21 | 9.8636 | 3.8 | 1.49241 / 57.66 |  |
| 22 | -309.252 | 20.501 | air |  |
| 23 | -28.5841 | 2.9 | 1.49241 / 57.66 |  |
| 24 | -8.4475 |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.6562E-04 | -2.7842E-06 | 1.9045E-07 | -3.549E-09 |
| 3 | 0 | -6.7756E-04 | 5.7243E-06 | -7.3587E-07 | -2.6009E-09 |
| 7 | 0 | 2.0717E-04 | -6.274E-05 | 3.0001E-06 | -3.0416E-08 |
| 14 | 0 | -3.4821E-04 | 3.0552E-06 | -8.4034E-08 | -2.855E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.35 |  | 0.006 | printed | Embodiment 11 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.31 |  | 0.01572 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.94 dioptres of that.
- The distance of the object is not printed. 3000 mm is taken because the light then leaves with
  nearly the same convergence at every position.
- The table was read by an AI from the text of the patent and traced before it was taken.
