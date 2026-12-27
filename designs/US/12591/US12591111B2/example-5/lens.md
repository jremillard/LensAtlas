# Camera lens, 9 elements, 6.892 mm

- lens: US12591111B2/example-5
- source: US12591111B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.892
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 9 elements with spherical surfaces only. The focal length is 6.892 mm.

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
| 1 | 2.733 | 0.93 | 1.546 / 56 | element 1 |
| 2 | 12.395 | 0.066 | air |  |
| 3 | 12.018 | 0.28 | 1.546 / 56 | element 2 |
| 4 | 14.454 | 0.053 | air |  |
| 5 | 9.129 | 0.26 | 1.687 / 18.4 | element 3 |
| 6 | 4.769 | 0.467 | air |  |
| 7 | -54.759 | 0.333 | 1.546 / 56 | element 4, conic |
| 8 | -53.114 | 0.276 | air | conic |
| 9 | 58.921 | 0.4 | 1.667 / 20.4 | element 5, conic |
| 10 | 21.238 | 0.589 | air | conic |
| 11 | 11.22 | 0.493 | 1.57 / 37.4 | element 6, conic |
| 12 | 15.372 | 0.516 | air | conic |
| 13 | 3.613 | 0.446 | 1.546 / 56 | element 7, conic |
| 14 | 13.295 | 0.09 | air | conic |
| 15 | 17 | 0.38 | 1.57 / 37.4 | element 8, conic |
| 16 | 16.313 | 0.766 | air | conic |
| 17 | 6.03 | 0.501 | 1.546 / 56 | element 9, conic |
| 18 | 2.031 | 0.37 | air | conic |
| 19 | infinity | 0.11 | 1.518 / 64.2 |  |
| 20 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 7 | 94.9813 |
| 8 | 24.4712 |
| 9 | 1.6345 |
| 10 | -5.5726 |
| 11 | -31.7127 |
| 12 | -81.9689 |
| 13 | -4.4171 |
| 14 | -29.8505 |
| 15 | -36.3656 |
| 16 | 11.9405 |
| 17 | -72.7544 |
| 18 | -6.9289 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.892 | mm | 0.0276 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.209 | mm | 0.0497 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 125.456 | mm | 1 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.898 | mm | 0.119 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3022.289 | mm | 24.2 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -50.003 | mm | 0.4 | printed | TABLE-US-00013 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 69.83 | mm | 0.559 | printed | TABLE-US-00013 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.938 | mm | 0.0715 | printed | TABLE-US-00013 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -886.026 | mm | 7.09 | printed | TABLE-US-00013 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.865 | mm | 0.0469 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
