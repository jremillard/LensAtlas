# Miniature camera lens, 6 elements, 6 mm

- lens: US11644649B2/table-29
- source: US11644649B2
- example: Table 29, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: not given
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6 mm, with a half field
of 23.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2823 behind surface 4, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6876 | 0.8242 | 1.55 / 56.1 | element 1, asphere |
| 2 | 119.2281 | 0.03 | air | asphere |
| 3 | 6.3234 | 0.21 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.1685 | 0.3337 | air | asphere |
| 5 | 2.2113 | 0.21 | 1.55 / 56.1 | element 3, asphere |
| 6 | 2.1353 | 0.4785 | air | asphere |
| 7 | -8.5036 | 0.3238 | 1.65 / 23.5 | element 4, asphere |
| 8 | -3.9775 | 0.899 | air | asphere |
| 9 | -2.517 | 0.21 | 1.55 / 56.1 | element 5, asphere |
| 10 | -3.7787 | 0.8469 | air | asphere |
| 11 | -2.8349 | 0.188 | 1.55 / 56.1 | element 6, asphere |
| 12 | -13.1118 | 0.3779 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.3781 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0587 | -0.0027886 | -0.0033967 | 0.0023869 | 0.0041333 | -0.01071 | 0.0065592 | -0.0013826 |
| 2 | 99 | -0.033428 | 0.16582 | -0.36048 | 0.42642 | -0.27333 | 0.089771 | -0.011919 |
| 3 | 10.4572 | -0.067983 | 0.1995 | -0.40651 | 0.50872 | -0.3132 | 0.079458 | -0.0037975 |
| 4 | 0.6295 | -0.040752 | 0.10347 | -0.20807 | 0.52314 | -0.57495 | 0.39187 | -0.14321 |
| 5 | -0.2391 | -0.058896 | -0.0141 | 0.22755 | -0.23721 | 0.47904 | -0.51711 | 0.19075 |
| 6 | 0.2905 | -0.059838 | -0.031427 | 0.31046 | -0.50639 | 0.93694 | -0.86918 | 0.30455 |
| 7 | -26.3893 | -0.026361 | -0.024802 | 0.0050872 | 0.0090472 | 0.081373 | -0.13803 | 0.064164 |
| 8 | 3.023 | -0.013557 | -0.031356 | 0.026269 | -0.10057 | 0.22236 | -0.21842 | 0.079468 |
| 9 | 3.0693 | 0.047887 | -0.2163 | 0.10809 | 0.072765 | -0.20034 | 0.14711 | -0.030779 |
| 10 | 2.1295 | 0.090525 | -0.21704 | 0.19143 | -0.11743 | 0.04803 | -0.0075756 | -0.0002293 |
| 11 | -0.4165 | -0.0016458 | 0.0056664 | -0.0051422 | 0.0035937 | -0.00098724 | 0.0001295 | -7.4019e-06 |
| 12 | -50.591 | -0.07018 | 0.034466 | -0.021261 | 0.010294 | -0.0030012 | 0.00046854 | -2.9708e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.5 | printed | lens table of Table 29 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.13 | mm | 0.0313 | printed | Table 28 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.05 | mm | 0.0505 | printed | Table 28 in text.md |
| f_element3 | focal length of element 3 in air |  | -4914.81 | mm | 491 | printed | Table 28 in text.md |
| f_element4 | focal length of element 4 in air |  | 11.26 | mm | 0.113 | printed | Table 28 in text.md |
| f_element5 | focal length of element 5 in air |  | -14.66 | mm | 0.147 | printed | Table 28 in text.md |
| f_element6 | focal length of element 6 in air |  | -6.67 | mm | 0.0667 | printed | Table 28 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.888 mm and the patent prints 6.00. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The focal length of the single lens `f_element3` is a difference of two nearly equal powers and
  changes from -5786 to -4635 with the last digit of the index, which is printed with two decimals
  only.
