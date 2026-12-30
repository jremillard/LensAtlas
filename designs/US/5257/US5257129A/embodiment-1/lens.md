# Zoom viewfinder, angular magnification 0.36 to 0.76

- lens: US5257129A/embodiment-1
- source: US5257129A
- example: Embodiment 1 in text.md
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
0.76 times as large as without it. The patent's title is "Real image type variable magnification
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
| 1 | 0.36 | 32.5 | 8.34 | 13.84 | 0.5 |
| 2 | not given | not given | 4.157 | 10.746 | 7.784 |
| 3 | 0.76 | 16 | 4.127 | 3.53 | 15.029 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.6124 | 1 | 1.58362 / 30.37 |  |
| 2 | 7.3448 | d2 | air | asphere |
| 3 | 4.2291 | 1.5 | 1.4923 / 57.71 | asphere |
| 4 | 4.9451 | d4 | air |  |
| 5 | 22.357 | 2.8131 | 1.4923 / 57.71 | asphere |
| 6 | -15.9292 | d6 | air |  |
| 7 | 13.8872 | 20.5 | 1.4923 / 57.71 | asphere |
| 8 | infinity | 1 | air |  |
| 9 | infinity | 25 | 1.4923 / 57.71 |  |
| 10 | infinity | 1.3916 | air |  |
| 11 | 19.0006 | 4.8975 | 1.4923 / 57.71 | asphere |
| 12 | -20.7486 | 18.9969 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -5.9278E-04 | -1.6171E-05 | 6.952E-07 |
| 3 | 0 | -7.9977E-04 | 6.4308E-06 | -2.3514E-06 |
| 5 | 0 | -5.0483E-05 | -2.3564E-06 | 1.0484E-07 |
| 7 | 0 | -1.0553E-04 | 3.989E-06 | -8.5819E-08 |
| 11 | 0 | -6.6373E-05 | 1.4072E-07 | -5.9412E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.36 |  | 0.006 | printed | Embodiment 1 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.76 |  | 0.00912 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.61 dioptres of that.
- The table was read by an AI from the text of the patent and traced before it was taken.
