# Viewfinder, 5 elements, angular magnification 0.511 to 1.52

- lens: US5086353A/embodiment-3
- source: US5086353A
- example: Table 3, Embodiment 3 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Minolta Camera Kabushiki Kaisha from the patent "Variable magnification viewfinder
optical system". It has 5 elements, 4 of the surfaces are aspheric. The angular magnification is
0.511 to 1.52. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.511 | 19 | 26.277 |
| 2 | 1.016 | 5.7 | 36.09 |
| 3 | 1.525 | 1.2 | 46 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21 | 1 | 1.584 / 31 | element 1, asphere |
| 2 | 37.4935 | d2 | air |  |
| 3 | 14 | 2.5 | 1.4914 / 57.82 | element 2, asphere |
| 4 | -17.63 | d4 | air |  |
| 5 | 14 | 3.5 | 1.4914 / 57.82 | element 3, asphere |
| 6 | -100 | 20.07 | air |  |
| 7 | -100 | 1.3 | 1.584 / 31 | element 4 |
| 8 | 9.3 | 0.5 | air |  |
| 9 | 8 | 3.6 | 1.4914 / 57.82 | element 5, asphere |
| 10 | -13.17 | 13 | air |  |
| 11 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -9 |
| 3 | -5.6 |
| 5 | -2.2 |
| 9 | -0.99 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.511 |  | 0.006 | printed | Table 3, Embodiment 3 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 1.016 |  | 0.0061 | printed | Table 3, Embodiment 3 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.525 |  | 0.0092 | printed | Table 3, Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints epsilon; the surface formula has sqrt(1 - epsilon C^2 h^2), so K = epsilon - 1.
  All other aspheric terms are zero (text).
- The text calls surface 11 the pupil; it is the last row here.
- Printed dioptres in the middle: -1.001, -0.999, -1.
- With the printed numbers the light leaves with -1, -1, -1 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
