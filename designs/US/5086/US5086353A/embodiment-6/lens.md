# Viewfinder, 7 elements, angular magnification 0.468 to 1.4

- lens: US5086353A/embodiment-6
- source: US5086353A
- example: Table 6, Embodiment 6 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Minolta Camera Kabushiki Kaisha from the patent "Variable magnification viewfinder
optical system". It has 7 elements, 6 of the surfaces are aspheric. The angular magnification is
0.468 to 1.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d4 | d8 |
|---|---|---|---|
| 1 | 0.468 | 23.4 | 26.49 |
| 2 | 0.936 | 6.225 | 38.53 |
| 3 | 1.404 | 0.5 | 50.57 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.346 | 1.2 | 1.584 / 31 | element 1 |
| 2 | 27.047 | 2 | air | asphere |
| 3 | -79.748 | 1.2 | 1.584 / 31 | element 2 |
| 4 | 26.443 | d4 | air | asphere |
| 5 | -212.904 | 4 | 1.4914 / 57.82 | element 3 |
| 6 | -17.328 | 1 | air | asphere |
| 7 | 67.021 | 2.5 | 1.4914 / 57.82 | element 4 |
| 8 | -28.8 | d8 | air | asphere |
| 9 | 14.3 | 3.4 | 1.4914 / 57.82 | element 5, asphere |
| 10 | -75 | 25.5 | air |  |
| 11 | -94.616 | 1.3 | 1.584 / 31 | element 6 |
| 12 | 9.209 | 0.5 | air |  |
| 13 | 8 | 3.7 | 1.4914 / 57.82 | element 7, asphere |
| 14 | -13.181 | 13 | air |  |
| 15 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.249509 |
| 4 | -0.409834 |
| 6 | -0.153194 |
| 8 | -0.130454 |
| 9 | -1.6 |
| 13 | -1.15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.468 |  | 0.006 | printed | Table 6, Embodiment 6 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.936 |  | 0.006 | printed | Table 6, Embodiment 6 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.404 |  | 0.0084 | printed | Table 6, Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints epsilon; the surface formula has sqrt(1 - epsilon C^2 h^2), so K = epsilon - 1.
  All other aspheric terms are zero (text).
- The text calls surface 15 the pupil; it is the last row here.
- Printed dioptres in the middle: -1, -1, -0.999.
- With the printed numbers the light leaves with -1, -1, -1 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
