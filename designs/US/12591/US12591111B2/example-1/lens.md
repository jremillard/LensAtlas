# Camera lens, 9 elements, 6.897 mm

- lens: US12591111B2/example-1
- source: US12591111B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.897
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 9 elements with spherical surfaces only. The focal length is 6.897 mm.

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
| 1 | 2.734 | 0.92 | 1.546 / 56 | element 1 |
| 2 | 12.479 | 0.065 | air |  |
| 3 | 12.093 | 0.28 | 1.546 / 56 | element 2 |
| 4 | 14.467 | 0.062 | air |  |
| 5 | 9.129 | 0.26 | 1.687 / 18.4 | element 3 |
| 6 | 4.775 | 0.466 | air |  |
| 7 | -48 | 0.325 | 1.546 / 56 | element 4, conic |
| 8 | -53.114 | 0.278 | air | conic |
| 9 | 50.934 | 0.4 | 1.667 / 20.4 | element 5, conic |
| 10 | 20.518 | 0.587 | air | conic |
| 11 | 11.504 | 0.5 | 1.57 / 37.4 | element 6, conic |
| 12 | 15.852 | 0.517 | air | conic |
| 13 | 3.582 | 0.452 | 1.546 / 56 | element 7, conic |
| 14 | 12.821 | 0.092 | air | conic |
| 15 | 17 | 0.38 | 1.57 / 37.4 | element 8, conic |
| 16 | 16.313 | 0.769 | air | conic |
| 17 | 6.016 | 0.503 | 1.546 / 56 | element 9, conic |
| 18 | 2.039 | 0.37 | air | conic |
| 19 | infinity | 0.11 | 1.518 / 64.2 |  |
| 20 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 7 | 82.7021 |
| 8 | 42.8501 |
| 9 | 5.8806 |
| 10 | -4.3158 |
| 11 | -32.0457 |
| 12 | -83.0221 |
| 13 | -4.3714 |
| 14 | -31.5006 |
| 15 | -32.6222 |
| 16 | 11.9115 |
| 17 | -69.6098 |
| 18 | -6.9418 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.897 | mm | 0.0276 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.202 | mm | 0.0496 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 129.516 | mm | 1.04 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.934 | mm | 0.119 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -933.596 | mm | 7.47 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -51.789 | mm | 0.414 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 70.584 | mm | 0.565 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.946 | mm | 0.0716 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -886.213 | mm | 7.09 | printed | TABLE-US-00001 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.912 | mm | 0.0473 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
