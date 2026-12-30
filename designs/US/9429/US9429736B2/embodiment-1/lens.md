# Camera lens, 6 elements, 4.09 mm

- lens: US9429736B2/embodiment-1
- source: US9429736B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.09
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 6
elements and 12 aspheric surfaces. The focal length is 4.09 mm.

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
| 1 | 1.526 | 0.368 | 1.546 / 56.1 | element 1, asphere |
| 2 | 40.7516 | 0.103 | air | asphere |
| 3 | 3.304 | 0.265 | 1.639 / 23.4 | element 2, asphere |
| 4 | 1.6417 | 0.346 | air | asphere |
| 5 | 60.4625 | 0.396 | 1.546 / 56.1 | element 3, asphere |
| 6 | 28.6383 | 0.28 | air | asphere |
| 7 | -11.4963 | 0.452 | 1.546 / 56.1 | element 4, asphere |
| 8 | -1.8821 | 0.2 | air | asphere |
| 9 | -1.0947 | 0.366 | 1.641 / 24 | element 5, asphere |
| 10 | -1.4527 | 0.389 | air | asphere |
| 11 | 3.6227 | 0.867 | 1.546 / 56.1 | element 6, asphere |
| 12 | 1.5733 | 0.261 | air | asphere |
| 13 | infinity | 0.3 | 1.519 / 64.2 |  |
| 14 | infinity | 0.397 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.274 | -0.009 | 0.005 | -0.006 | -0.003 | 0.041 |
| 2 | 0 | -0.066 | 0.281 | -0.512 | 0.53 | -0.243 |
| 3 | 0 | -0.155 | 0.485 | -0.794 | 0.716 | -0.297 |
| 4 | 0.126 | -0.113 | 0.384 | -0.517 | 0.422 | -0.13 |
| 5 | -6.264 | -0.123 | 0.105 | -0.067 | -0.041 | 0 |
| 6 | -0.264 | -0.123 | 0.105 | -0.067 | -0.041 | 0 |
| 7 | 0 | -0.155 | 0.019 | -0.149 | 0.32 | -0.205 |
| 8 | 0 | 0.012 | 0.003 | -0.09 | 0.137 | -0.05 |
| 9 | -3.056 | 0.037 | -0.033 | -0.013 | 0.047 | -0.044 |
| 10 | -2.403 | 0.02 | -0.015 | 0.014 | -0.001 | -0.006 |
| 11 | 0.961 | -0.205 | 0.095 | -0.025 | 0.003 | 0 |
| 12 | -5.499 | -0.07 | 0.026 | -0.006 | 0.001 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09 | mm | 0.0164 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the aspheric terms with three decimals only. On the axis the lens is sharp to
  f/4. Toward the edge of surfaces 11 and 12 the rounding of A10 and A12 moves the surface by more
  than a wavelength, so real rays do not focus well over the field.
- **Doubtful values:** the aspheric row of surface 6. The patent prints there the radius and the
  terms of surface 5 once more, with K -0.264 instead of -6.264. The terms are given as printed.
