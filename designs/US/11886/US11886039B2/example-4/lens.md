# Miniature camera lens, 6 elements, 3.55 mm

- lens: US11886039B2/example-4
- source: US11886039B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.55
- f_number: not given
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 3.55 mm, with a half field
of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3419 | air | 0 in the patent, stop |
| 2 | 1.2221 | 0.5707 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 5.0658 | 0.0494 | air | 2 in the patent, asphere |
| 4 | -2719.9 | 0.2 | 1.68 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 5.0174 | 0.2097 | air | 4 in the patent, asphere |
| 6 | 8.2712 | 0.193 | 1.65 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 7.5193 | 0.2178 | air | 6 in the patent, asphere |
| 8 | -11.4739 | 0.3121 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -5.7273 | 0.4385 | air | 8 in the patent, asphere |
| 10 | 3.3113 | 0.3864 | 1.62 / 25.9 | 9 in the patent, element 5, asphere |
| 11 | -1000 | 0.4712 | air | 10 in the patent, asphere |
| 12 | -1.5533 | 0.3739 | 1.54 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 8.4165 | 0.1753 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.29 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -0.0045 | 0.073321 | -0.36423 | 1.044 | -1.7462 | 1.5398 | -0.64253 |  |  |
| 3 | 0 | -0.17355 | 0.14567 | 0.93076 | -5.0465 | 13.589 | -22.593 | 21.555 | -8.9596 |  |
| 4 | 0 | -0.15038 | 0.54654 | 0.27515 | -4.686 | 14.64 | -25.2 | 25.036 | -10.874 |  |
| 5 | 0 | -0.0123 | 0.36608 | 1.5476 | -13.306 | 48.054 | -97.27 | 107.38 | -48.97 |  |
| 6 | 0 | -0.32221 | -0.02295 | 3.7669 | -32.295 | 130.54 | -292.13 | 346.66 | -175.58 | 9.673 |
| 7 | 0 | -0.2819 | 0.045036 | 1.6217 | -9.9876 | 28.706 | -45.439 | 38.251 | -13.031 |  |
| 8 | 87.2216 | -0.22353 | 0.077497 | 0.76465 | -2.9713 | 6.3319 | -7.8353 | 5.5704 | -2.1196 | 0.33589 |
| 9 | -0.7093 | -0.24112 | 0.023427 | 0.63391 | -1.8355 | 3.1419 | -3.0357 | 1.6183 | -0.44686 | 0.050076 |
| 10 | -50.4493 | 0.11462 | -0.40166 | 0.3304 | -0.14451 | -0.02649 | 0.062546 | -0.02718 | 0.005058 | -0.00036 |
| 11 | 95 | 0.13545 | -0.23856 | 0.01947 | 0.18897 | -0.2199 | 0.12393 | -0.03812 | 0.006092 | -0.0004 |
| 12 | -1.3536 | -0.01921 | -0.00738 | 0.006761 | 0.010875 | -0.00886 | 0.002793 | -0.00046 | 3.84e-05 | -1.3e-06 |
| 13 | -29.5355 | -0.14142 | 0.0911 | -0.05466 | 0.026391 | -0.00849 | 0.00165 | -0.00018 | 1.08e-05 | -2.5e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.052 | printed | lens table of Example 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.8 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_element6 | focal length of element 6 in air |  | -2.41 | mm | 0.0193 | printed | lens table of Example 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -7.39 | mm | 0.0591 | printed | lens table of Example 4 in text.md |
| f_element3 | focal length of element 3 in air |  | -142.67 | mm | 1.14 | printed | lens table of Example 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 20.55 | mm | 0.164 | printed | lens table of Example 4 in text.md |
| f_element5 | focal length of element 5 in air |  | 5.33 | mm | 0.0426 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 3.505 mm and the patent prints 3.55. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
