# Miniature camera lens, 6 elements, 5.98 mm, f/2.18

- lens: US11698514B2/embodiment-4
- source: US11698514B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.98
- f_number: 2.18
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.98 mm at f/2.18, with a half field
of 23.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6412 | air | 0 in the patent, stop |
| 2 | 1.5526 | 1.1387 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -10.9288 | 0.1085 | air | 2 in the patent, asphere |
| 4 | -8.2425 | 0.2407 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 4.0571 | 0.5989 | air | 4 in the patent, asphere |
| 6 | -5.5567 | 0.288 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | -2.5967 | 0.0673 | air | 6 in the patent, asphere |
| 8 | -4.5855 | 0.24 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 5.9993 | 0.6222 | air | 8 in the patent, asphere |
| 10 | -7.6167 | 0.2939 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -17.2742 | 0.6039 | air | 10 in the patent, asphere |
| 12 | -12.3734 | 0.5148 | 1.64 / 23.5 | 11 in the patent, element 6, asphere |
| 13 | 18.5105 | 0.0656 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.5474 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.3093 | 0.012605 | -0.028264 | 0.10008 | -0.1816 | 0.20503 | -0.1444 | 0.061876 | -0.014626 | 0.0014107 |
| 3 | 24.2699 | -0.018932 | 0.17738 | -0.43269 | 0.74508 | -0.92049 | 0.76689 | -0.40497 | 0.12177 | -0.015773 |
| 4 | -38.4612 | -0.10321 | 0.36259 | -0.69812 | 0.93336 | -0.88945 | 0.58968 | -0.25627 | 0.066203 | -0.0077527 |
| 5 | -67.88 | 0.016332 | 0.14877 | -0.72038 | 2.2319 | -4.5368 | 5.7573 | -4.3654 | 1.8033 | -0.31263 |
| 6 | -17.8578 | -0.10978 | 0.27787 | -2.0302 | 9.7798 | -32.652 | 67.294 | -83.197 | 56.435 | -16.1 |
| 7 | -68.0373 | -0.52142 | 2.6433 | -9.3667 | 24.395 | -45.905 | 59.29 | -50.081 | 24.935 | -5.5056 |
| 8 | -61.3208 | -0.40341 | 1.5452 | -4.092 | 7.6572 | -8.812 | 5.5233 | -1.9024 | 0.66167 | -0.24139 |
| 9 | -11.3562 | -0.26119 | 0.64001 | -1.4105 | 2.7404 | -3.5803 | 3.1338 | -1.8753 | 0.70967 | -0.12562 |
| 10 | 0 | -0.0037498 | -0.049764 | 0.14342 | -0.27263 | 0.3362 | -0.24234 | 0.099212 | -0.02147 | 0.0019118 |
| 11 | 0 | 0.011265 | -0.014595 | 0.029654 | -0.051314 | 0.050188 | -0.027245 | 0.0081482 | -0.0012492 | 7.5759e-05 |
| 12 | 1.4137 | -0.084475 | 0.054352 | -0.0086947 | -0.013379 | 0.012146 | -0.0051036 | 0.0012002 | -0.00014958 | 7.6512e-06 |
| 13 | 0 | -0.12829 | 0.092309 | -0.071005 | 0.045744 | -0.021661 | 0.0069018 | -0.0013861 | 0.00015687 | -7.498e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.98 | mm | 0.12 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.57 | mm | 0.0206 | printed | lens table of Embodiment 4 in text.md |
| f_element6 | focal length of element 6 in air |  | -11.43 | mm | 0.0914 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.05 | mm | 0.0324 | printed | lens table of Embodiment 4 in text.md |
| f_element3 | focal length of element 3 in air |  | 7.04 | mm | 0.0563 | printed | lens table of Embodiment 4 in text.md |
| f_element4 | focal length of element 4 in air |  | -4.72 | mm | 0.0378 | printed | lens table of Embodiment 4 in text.md |
| f_element5 | focal length of element 5 in air |  | -25.23 | mm | 0.202 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.879 mm and the patent prints 5.98. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
