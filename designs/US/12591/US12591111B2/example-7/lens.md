# Camera lens, 9 elements, 6.84 mm

- lens: US12591111B2/example-7
- source: US12591111B2
- example: Example 7, TABLE-US-00019 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.84
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 9 elements with spherical surfaces only. The focal length is 6.84 mm.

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
| 1 | 2.737 | 0.913 | 1.546 / 56 | element 1 |
| 2 | 12.091 | 0.065 | air |  |
| 3 | 11.766 | 0.295 | 1.546 / 56 | element 2 |
| 4 | 15.223 | 0.059 | air |  |
| 5 | 9.481 | 0.242 | 1.677 / 19.2 | element 3 |
| 6 | 4.748 | 0.466 | air |  |
| 7 | -81.868 | 0.318 | 1.546 / 56 | element 4, conic |
| 8 | -74.556 | 0.273 | air | conic |
| 9 | 35.458 | 0.375 | 1.667 / 20.4 | element 5, conic |
| 10 | 16.466 | 0.582 | air | conic |
| 11 | 9.971 | 0.499 | 1.57 / 37.4 | element 6, conic |
| 12 | 13.773 | 0.538 | air | conic |
| 13 | 3.651 | 0.432 | 1.546 / 56 | element 7, conic |
| 14 | 12.801 | 0.09 | air | conic |
| 15 | 13.9 | 0.4 | 1.57 / 37.4 | element 8, conic |
| 16 | 16.373 | 0.765 | air | conic |
| 17 | 6.079 | 0.494 | 1.546 / 56 | element 9, conic |
| 18 | 2.021 | 0.37 | air | conic |
| 19 | infinity | 0.11 | 1.518 / 64.2 |  |
| 20 | infinity | 0.793 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 7 | -81.4017 |
| 8 | 87.7749 |
| 9 | 24.2949 |
| 10 | -10.337 |
| 11 | -10.337 |
| 12 | -90.0223 |
| 13 | -4.414 |
| 14 | -30.8854 |
| 15 | -43.9068 |
| 16 | 11.7047 |
| 17 | 11.7047 |
| 18 | -6.9742 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.84 | mm | 0.0274 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.262 | mm | 0.0501 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 92.074 | mm | 0.737 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.344 | mm | 0.115 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1505.037 | mm | 12 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -46.461 | mm | 0.372 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 60.447 | mm | 0.484 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 9.198 | mm | 0.0736 | printed | TABLE-US-00019 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 152.439 | mm | 1.22 | printed | TABLE-US-00019 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.791 | mm | 0.0463 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
