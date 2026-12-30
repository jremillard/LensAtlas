# Zoom viewfinder, angular magnification 0.4 to 1

- lens: US5257129A/embodiment-8
- source: US5257129A
- example: Embodiment 8 in text.md
- type: viewfinder
- elements: 7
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
- Stop: surface 15.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 35.3 | 7.6548 | 10.6053 | 1.0336 |
| 2 | not given | not given | 1.4072 | 9.252 | 8.6345 |
| 3 | 1 | 14.75 | 1.0336 | 1.2403 | 17.0198 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.398 | 1 | 1.58362 / 30.37 |  |
| 2 | 8.622 | d2 | air | asphere |
| 3 | 8.0187 | 1.5 | 1.4926 / 58.02 | asphere |
| 4 | 13.7059 | d4 | air |  |
| 5 | 25.5346 | 3 | 1.4926 / 58.02 | asphere |
| 6 | -13.0422 | d6 | air |  |
| 7 | 19.0289 | 21 | 1.4926 / 58.02 |  |
| 8 | infinity | 1.079 | air |  |
| 9 | 23.734 | 30.44 | 1.4926 / 58.02 |  |
| 10 | infinity | 1.762 | air |  |
| 11 | 13.3854 | 5.55 | 1.4926 / 58.02 |  |
| 12 | -19.4165 | 1 | air | asphere |
| 13 | 27.9399 | 1.5 | 1.58362 / 30.37 |  |
| 14 | 13.6658 | 15 | air |  |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -1.9069E-04 | -5.7234E-06 |
| 3 | 0 | -1.9088E-04 | -6.2144E-06 |
| 5 | 0 | -8.02E-05 | -2.9899E-06 |
| 12 | 0 | -1.4482E-04 | -3.7105E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.006 | printed | Embodiment 8 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1 |  | 0.012 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.49 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.78 dioptres of that.
- The distance of the object is not printed. 3000 mm is taken because the light then leaves with
  nearly the same convergence at every position.
- The table was read by an AI from the text of the patent and traced before it was taken.
