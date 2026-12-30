# Viewfinder, 6 elements, angular magnification 0.508 to 1.52

- lens: US5086353A/embodiment-1
- source: US5086353A
- example: Table 1, Embodiment 1 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Minolta Camera Kabushiki Kaisha from the patent "Variable magnification viewfinder
optical system". It has 6 elements, 4 of the surfaces are aspheric. The angular magnification is
0.508 to 1.52. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d6 |
|---|---|---|---|
| 1 | 0.508 | 26.596 | 27.562 |
| 2 | 1.016 | 7.024 | 39.572 |
| 3 | 1.524 | 0.5 | 51.582 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.13 | 1.148 | 1.713 / 53.93 | element 1, asphere |
| 2 | 46.17 | d2 | air |  |
| 3 | 24.515 | 5 | 1.4914 / 57.32 | element 2, asphere |
| 4 | -13.289 | 0.5 | air |  |
| 5 | -9.178 | 1.5 | 1.584 / 31 | element 3 |
| 6 | -10.782 | d6 | air |  |
| 7 | 16.809 | 3.4 | 1.4914 / 57.32 | element 4, asphere |
| 8 | -57.466 | 25.5 | air |  |
| 9 | -94.616 | 1.3 | 1.584 / 31 | element 5 |
| 10 | 9.209 | 0.5 | air |  |
| 11 | 8 | 3.7 | 1.4914 / 57.82 | element 6, asphere |
| 12 | -13.181 | 13 | air |  |
| 13 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -5.000107 |
| 3 | -4.608165 |
| 7 | -2.316301 |
| 11 | -1.0075 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.508 |  | 0.006 | printed | Table 1, Embodiment 1 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 1.016 |  | 0.0061 | printed | Table 1, Embodiment 1 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.524 |  | 0.0091 | printed | Table 1, Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints epsilon; the surface formula has sqrt(1 - epsilon C^2 h^2), so K = epsilon - 1.
  All other aspheric terms are zero (text).
- The text calls surface 13 the pupil; it is the last row here.
- Printed dioptres in the middle: -0.909, -0.909, -0.909.
- With the printed numbers the light leaves with -0.91, -0.9, -0.9 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
