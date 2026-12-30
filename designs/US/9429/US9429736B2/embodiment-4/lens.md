# Camera lens, 6 elements, 4.07 mm

- lens: US9429736B2/embodiment-4
- source: US9429736B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.07
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 6
elements and 12 aspheric surfaces. The focal length is 4.07 mm.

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
| 1 | 1.5876 | 0.546 | 1.546 / 56.1 | element 1, asphere |
| 2 | 28.2697 | 0.1 | air | asphere |
| 3 | 3.2326 | 0.282 | 1.639 / 23.4 | element 2, asphere |
| 4 | 1.6274 | 0.305 | air | asphere |
| 5 | 7.0777 | 0.28 | 1.546 / 56.1 | element 3, asphere |
| 6 | 4.5532 | 0.12 | air | asphere |
| 7 | 12.4861 | 0.463 | 1.546 / 56.1 | element 4, asphere |
| 8 | -3.8661 | 0.32 | air | asphere |
| 9 | -1.1565 | 0.36 | 1.641 / 24 | element 5, asphere |
| 10 | -1.483 | 0.102 | air | asphere |
| 11 | 2.4612 | 1.029 | 1.546 / 56.1 | element 6, asphere |
| 12 | 1.7573 | 0.223 | air | asphere |
| 13 | infinity | 0.3 | 1.519 / 64.2 |  |
| 14 | infinity | 0.573 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.209 | -0.013 | 0 | -0.029 | 0.005 | 0.017 |
| 2 | 0 | -0.16 | 0.378 | -0.622 | 0.533 | -0.223 |
| 3 | 0 | -0.288 | 0.607 | -0.814 | 0.62 | -0.191 |
| 4 | 0.567 | -0.208 | 0.386 | -0.436 | 0.251 | -0.022 |
| 5 | -6.264 | -0.087 | 0.064 | -0.071 | -0.032 | 0 |
| 6 | 1.931 | -0.081 | -0.007 | 0.018 | -0.03 | 0 |
| 7 | 0 | -0.068 | -0.002 | -0.162 | 0.375 | -0.254 |
| 8 | 0 | -0.004 | -0.001 | -0.09 | 0.137 | -0.05 |
| 9 | -5.285 | 0.011 | -0.008 | -0.013 | 0.047 | -0.044 |
| 10 | -5.84 | -0.066 | 0.045 | 0.01 | -0.009 | -0.004 |
| 11 | -6.322 | -0.18 | 0.082 | -0.021 | 0.003 | 0 |
| 12 | -4.217 | -0.079 | 0.026 | -0.006 | 0.001 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.07 | mm | 0.0163 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the aspheric terms with three decimals only. On the axis the lens is sharp to
  f/4. Toward the edge of surfaces 11 and 12 the rounding of A10 and A12 moves the surface by more
  than a wavelength, so real rays do not focus well over the field.
