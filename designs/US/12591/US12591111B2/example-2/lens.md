# Camera lens, 9 elements, 6.779 mm

- lens: US12591111B2/example-2
- source: US12591111B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.779
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 9 elements with spherical surfaces only. The focal length is 6.779 mm.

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
| 1 | 2.736 | 0.913 | 1.546 / 56 | element 1 |
| 2 | 12.06 | 0.065 | air |  |
| 3 | 11.75 | 0.296 | 1.546 / 56 | element 2 |
| 4 | 15.278 | 0.062 | air |  |
| 5 | 9.526 | 0.24 | 1.677 / 19.2 | element 3 |
| 6 | 4.734 | 0.46 | air |  |
| 7 | -108.003 | 0.309 | 1.546 / 56 | element 4, conic |
| 8 | -82.587 | 0.271 | air | conic |
| 9 | 32.856 | 0.375 | 1.667 / 20.4 | element 5, conic |
| 10 | 15.616 | 0.569 | air | conic |
| 11 | 9.574 | 0.498 | 1.57 / 37.4 | element 6, conic |
| 12 | 13.603 | 0.552 | air | conic |
| 13 | 3.677 | 0.42 | 1.546 / 56 | element 7, conic |
| 14 | 19.242 | 0.09 | air | conic |
| 15 | 19.402 | 0.401 | 1.57 / 37.4 | element 8, conic |
| 16 | 16.481 | 0.75 | air | conic |
| 17 | 6.114 | 0.49 | 1.546 / 56 | element 9, conic |
| 18 | 2.013 | 0.37 | air | conic |
| 19 | infinity | 0.11 | 1.518 / 64.2 |  |
| 20 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 7 | -94.0701 |
| 8 | 94.7821 |
| 9 | 26.7287 |
| 10 | -10.3246 |
| 11 | -26.8951 |
| 12 | -94.9971 |
| 13 | -4.5669 |
| 14 | -26.6451 |
| 15 | -44.4683 |
| 16 | 11.6714 |
| 17 | -86.9396 |
| 18 | -7.0478 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.779 | mm | 0.0271 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.263 | mm | 0.0501 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 90.48 | mm | 0.724 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.189 | mm | 0.114 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 639.761 | mm | 5.12 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -45.014 | mm | 0.36 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 54.246 | mm | 0.434 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.244 | mm | 0.066 | printed | TABLE-US-00004 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -201.979 | mm | 1.62 | printed | TABLE-US-00004 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.734 | mm | 0.0459 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
