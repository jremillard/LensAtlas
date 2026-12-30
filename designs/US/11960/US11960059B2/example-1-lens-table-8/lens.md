# Miniature camera lens, 6 elements, 4.73 mm

- lens: US11960059B2/example-1-lens-table-8
- source: US11960059B2
- example: Example 1 lens table 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.73
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.73 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 4.08.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9703 | 0.9131 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.5937 | 0.12 | air | asphere |
| 3 | 5.5063 | 0.2491 | 1.67 / 20.4 | element 2, stop, asphere |
| 4 | 2.9097 | 0.3057 | air | asphere |
| 5 | 7.1676 | 0.4217 | 1.55 / 56.1 | element 3, asphere |
| 6 | 10.1055 | 0.3211 | air | asphere |
| 7 | 9.9832 | 0.3528 | 1.64 / 23.8 | element 4, asphere |
| 8 | 13.7848 | 0.4195 | air | asphere |
| 9 | 7.3565 | 0.7609 | 1.55 / 56.1 | element 5, asphere |
| 10 | -14.07 | 0.2133 | air | asphere |
| 11 | 2.872 | 0.5635 | 1.56 / 36.8 | element 6, asphere |
| 12 | 1.3885 | 0.3139 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 |  |
| 14 | infinity | 0.6353 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.3752 | 0.035062 | 0.0025836 | -0.010025 | 0.011666 | -0.0075596 | 0.0024839 | -0.000371 |  |  |
| 2 | 0 | -0.062598 | 0.069543 | -0.051609 | 0.02127 | -0.0047558 | 0.0003684 |  |  |  |
| 3 | -23.3258 | -0.10126 | 0.14665 | -0.080903 | -0.012489 | 0.049618 | -0.02774 | 0.0052806 |  |  |
| 4 | -7.7694 | -0.041522 | 0.11124 | -0.073124 | 0.020966 | 0.0045529 | -0.0025443 |  |  |  |
| 5 | 0 | -0.052038 | 0.045535 | -0.10904 | 0.14903 | -0.13042 | 0.060242 | -0.011401 |  |  |
| 6 | 29.1525 | -0.042844 | -0.025741 | 0.10332 | -0.18961 | 0.16486 | -0.073624 | 0.013407 |  |  |
| 7 | -89.9 | -0.036811 | -0.070893 | 0.13852 | -0.12861 | 0.063406 | -0.01679 | 0.0017668 |  |  |
| 8 | 0 | -0.027841 | -0.099891 | 0.13121 | -0.085679 | 0.032309 | -0.0065084 | 0.00053567 |  |  |
| 9 | 0 | 0.095085 | -0.13359 | 0.084225 | -0.041293 | 0.014433 | -0.0032403 | 0.00043967 | -3.2826e-05 | 1.0365e-06 |
| 10 | 0 | 0.12645 | -0.071915 | 0.016964 | -0.0013819 | -0.00028987 | 8.6281e-05 | -8.2838e-06 | 2.8418e-07 |  |
| 11 | -6.1562 | -0.14392 | 0.063305 | -0.02155 | 0.0056783 | -0.0010932 | 0.00014625 | -1.2659e-05 | 6.2946e-07 | -1.3565e-08 |
| 12 | -4.9221 | -0.097032 | 0.045486 | -0.01846 | 0.0050375 | -0.00088237 | 9.9799e-05 | -7.1536e-06 | 2.978e-07 | -5.4837e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.73 | mm | 0.066 | printed | lens table of Example 1 lens table 8 in text.md |
| f_element1 | focal length of element 1 in air |  | 4.35 | mm | 0.0348 | printed | lens table of Example 1 lens table 8 in text.md |
| f_element2 | focal length of element 2 in air |  | -9.6 | mm | 0.0768 | printed | lens table of Example 1 lens table 8 in text.md |
| f_element3 | focal length of element 3 in air |  | 42.94 | mm | 0.344 | printed | lens table of Example 1 lens table 8 in text.md |
| f_element4 | focal length of element 4 in air |  | 54.43 | mm | 0.435 | printed | lens table of Example 1 lens table 8 in text.md |
| f_element5 | focal length of element 5 in air |  | 8.95 | mm | 0.0716 | printed | lens table of Example 1 lens table 8 in text.md |
| f_element6 | focal length of element 6 in air |  | -5.57 | mm | 0.0446 | printed | lens table of Example 1 lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 4.673 mm and the patent prints 4.73. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
