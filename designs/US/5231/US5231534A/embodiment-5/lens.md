# Zoom viewfinder, angular magnification 0.45 to 1.15

- lens: US5231534A/embodiment-5
- source: US5231534A
- example: Embodiment 5 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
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

- Object at a distance of 3000 from surface 1.
- Stop: surface 13.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d6 |
|---|---|---|---|---|
| 1 | 0.45 | 26.2 | 12.251 | 1 |
| 2 | not given | not given | 5.619 | 5.193 |
| 3 | 1.15 | 9.6 | 1.725 | 11.527 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.1577 | 1 | 1.58423 / 30.49 |  |
| 2 | 12.9702 | d2 | air | asphere |
| 3 | -7.707 | 1.091 | 1.58423 / 30.49 |  |
| 4 | -12.5496 | 0.1 | air |  |
| 5 | 9.4528 | 2.558 | 1.49241 / 57.66 | asphere |
| 6 | -7.628 | d6 | air |  |
| 7 | -69.1753 | 30.391 | 1.58423 / 30.49 | asphere |
| 8 | infinity | 1 | air |  |
| 9 | 16.3132 | 2 | 1.49241 / 57.66 |  |
| 10 | infinity | 18.35 | air |  |
| 11 | 19.0196 | 2.76 | 1.49241 / 57.66 |  |
| 12 | -23.4716 | 19.492 | air | asphere |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.7323E-04 | 9.1037E-05 | -4.5416E-06 |
| 5 | 0 | -1.1046E-03 | 1.7146E-05 | -1.6475E-07 |
| 7 | 0 | -1.6132E-04 | 1.5206E-05 | -5.7595E-07 |
| 12 | 0 | 4.9226E-05 | 1.1236E-06 | -1.679E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.45 |  | 0.006 | printed | Embodiment 5 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.15 |  | 0.0138 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.49 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.42 dioptres of that.
- The distance of the object is not printed. 3000 mm is taken because the light then leaves with
  nearly the same convergence, -0.5 dioptres, at every position.
- The table was read by an AI from the text of the patent and traced before it was taken.
