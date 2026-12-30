# Zoom viewfinder, angular magnification 0.33 to 1.33

- lens: US5257129A/embodiment-10
- source: US5257129A
- example: Embodiment 10 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd.: the eye looks through it and sees the scene 0.33 to
1.33 times as large as without it. The patent's title is "Real image type variable magnification
viewfinder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 14.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.33 | 27.3 | 14.4713 | 7.5191 | 0.3956 |
| 2 | not given | not given | 2.215 | 10.4973 | 9.6737 |
| 3 | 1.33 | 7.05 | 1 | 1 | 20.386 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -252.7357 | 1.028 | 1.58362 / 30.37 |  |
| 2 | 7.6102 | d2 | air | asphere |
| 3 | 5.3054 | 2.1 | 1.4926 / 58.02 | asphere |
| 4 | 10.7043 | 0.226 | air |  |
| 5 | 7.6077 | 1 | 1.58362 / 30.37 |  |
| 6 | 6.2686 | d6 | air |  |
| 7 | 10.1823 | 2.687 | 1.4926 / 58.02 | asphere |
| 8 | -23.239 | d8 | air |  |
| 9 | 56.7539 | 16.523 | 1.4926 / 58.02 |  |
| 10 | infinity | 1 | air |  |
| 11 | 15.713 | 28.862 | 1.4926 / 58.02 |  |
| 12 | infinity | 1.469 | air |  |
| 13 | 9.8776 | 3.539 | 1.4926 / 58.02 |  |
| 14 | 106.6582 |  | air | pupil of the eye, stop, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -5.0783E-04 | -1.4411E-06 | 7.4277E-08 |
| 3 | 0 | -8.9026E-04 | -1.2928E-05 | -2.1823E-09 |
| 7 | 0 | -2.5178E-04 | 8.7013E-06 | -1.0582E-06 |
| 14 | 0 | -1.6611E-04 | 1.3393E-06 | -6.4768E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.33 |  | 0.006 | printed | Embodiment 10 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.33 |  | 0.01596 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.74 dioptres of that.
- The distance of the object is not printed. 3000 mm is taken because the light then leaves with
  nearly the same convergence at every position.
- The table was read by an AI from the text of the patent and traced before it was taken.
