# Camera lens, 9 elements, 6.85 mm

- lens: US12591111B2/example-3
- source: US12591111B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.85
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 9 elements with spherical surfaces only. The focal length is 6.85 mm.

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
| 1 | 2.738 | 0.906 | 1.546 / 56 | element 1 |
| 2 | 12.118 | 0.067 | air |  |
| 3 | 11.796 | 0.293 | 1.546 / 56 | element 2 |
| 4 | 15.276 | 0.062 | air |  |
| 5 | 9.511 | 0.242 | 1.677 / 19.2 | element 3 |
| 6 | 4.756 | 0.466 | air |  |
| 7 | -80 | 0.318 | 1.546 / 56 | element 4, conic |
| 8 | -82.565 | 0.272 | air | conic |
| 9 | 33.797 | 0.377 | 1.667 / 20.4 | element 5, conic |
| 10 | 16.284 | 0.584 | air | conic |
| 11 | 9.85 | 0.495 | 1.57 / 37.4 | element 6, conic |
| 12 | 13.607 | 0.541 | air | conic |
| 13 | 3.649 | 0.429 | 1.546 / 56 | element 7, conic |
| 14 | 15.376 | 0.091 | air | conic |
| 15 | 17 | 0.401 | 1.57 / 37.4 | element 8, conic |
| 16 | 16.398 | 0.764 | air | conic |
| 17 | 6.093 | 0.493 | 1.546 / 56 | element 9, conic |
| 18 | 2.024 | 0.37 | air | conic |
| 19 | infinity | 0.11 | 1.518 / 64.2 |  |
| 20 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 7 | -94.9333 |
| 8 | 94.9207 |
| 9 | 25.1367 |
| 10 | -10.4559 |
| 11 | -28.0517 |
| 12 | -90.426 |
| 13 | -4.484 |
| 14 | -4.484 |
| 15 | -43.8087 |
| 16 | 11.8383 |
| 17 | -84.4472 |
| 18 | -7.0202 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.85 | mm | 0.0274 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.262 | mm | 0.0501 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 92.063 | mm | 0.737 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.349 | mm | 0.115 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4930.697 | mm | 39.4 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -47.527 | mm | 0.38 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 59.682 | mm | 0.477 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.648 | mm | 0.0692 | printed | TABLE-US-00007 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -1071.936 | mm | 8.58 | printed | TABLE-US-00007 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.796 | mm | 0.0464 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
