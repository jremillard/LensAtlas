# Camera lens, 6 elements, 4.08 mm

- lens: US9429736B2/embodiment-2
- source: US9429736B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.08
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 6
elements and 12 aspheric surfaces. The focal length is 4.08 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5579 | 0.524 | 1.546 / 56.1 | element 1, asphere |
| 2 | 52.8207 | 0.1 | air | asphere |
| 3 | 4.1293 | 0.265 | 1.639 / 23.4 | element 2, asphere |
| 4 | 1.8117 | 0.328 | air | asphere |
| 5 | 31.2499 | 0.468 | 1.546 / 56.1 | element 3, asphere |
| 6 | 19.7761 | 0.152 | air | asphere |
| 7 | -18.8115 | 0.468 | 1.546 / 56.1 | element 4, asphere |
| 8 | -1.8607 | 0.2 | air | asphere |
| 9 | -1.1485 | 0.374 | 1.641 / 24 | element 5, asphere |
| 10 | -1.4518 | 0.379 | air | asphere |
| 11 | 5.3377 | 0.81 | 1.546 / 56.1 | element 6, asphere |
| 12 | 1.5809 | 0.23 | air | asphere |
| 13 | infinity | 0.3 | 1.519 / 64.2 |  |
| 14 | infinity | 0.3972 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.264 | -0.008 | 0.002 | -0.011 | -0.01 | 0.034 |
| 2 | 0 | -0.073 | 0.265 | -0.513 | 0.524 | -0.26 |
| 3 | 0 | -0.17 | 0.477 | -0.793 | 0.732 | -0.309 |
| 4 | -0.359 | -0.12 | 0.376 | -0.514 | 0.4 | -0.143 |
| 5 | -6.264 | -0.122 | 0.081 | -0.053 | -0.049 | 0 |
| 6 | 1.931 | -0.196 | 0.015 | 0.026 | -0.059 | 0 |
| 7 | 0 | -0.193 | -0.005 | -0.143 | 0.32 | -0.207 |
| 8 | 0 | 0.008 | -0.005 | -0.09 | 0.137 | -0.05 |
| 9 | -3.133 | 0.031 | -0.035 | -0.013 | 0.047 | -0.044 |
| 10 | -2.7 | 0.01 | -0.015 | 0.015 | -0.001 | -0.006 |
| 11 | 2.421 | -0.214 | 0.094 | -0.024 | 0.003 | 0 |
| 12 | -6.412 | -0.07 | 0.025 | -0.006 | 0.001 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.08 | mm | 0.0163 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the aspheric terms with three decimals only. On the axis the lens is sharp to
  f/4. Toward the edge of surfaces 11 and 12 the rounding of A10 and A12 moves the surface by more
  than a wavelength, so real rays do not focus well over the field.
