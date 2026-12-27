# Camera lens, 9 elements, 6.878 mm

- lens: US12591111B2/example-4
- source: US12591111B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.878
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 9 elements with spherical surfaces only. The focal length is 6.878 mm.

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
| 1 | 2.736 | 0.904 | 1.546 / 56 | element 1 |
| 2 | 12.08 | 0.066 | air |  |
| 3 | 11.749 | 0.293 | 1.546 / 56 | element 2 |
| 4 | 15.11 | 0.063 | air |  |
| 5 | 9.422 | 0.242 | 1.677 / 19.2 | element 3 |
| 6 | 4.734 | 0.465 | air |  |
| 7 | -68.855 | 0.31 | 1.546 / 56 | element 4, conic |
| 8 | -58.708 | 0.274 | air | conic |
| 9 | 50.719 | 0.4 | 1.667 / 20.4 | element 5, conic |
| 10 | 18.805 | 0.59 | air | conic |
| 11 | 10.245 | 0.492 | 1.57 / 37.4 | element 6, conic |
| 12 | 14.366 | 0.529 | air | conic |
| 13 | 3.614 | 0.435 | 1.546 / 56 | element 7, conic |
| 14 | 13.462 | 0.101 | air | conic |
| 15 | 17 | 0.399 | 1.57 / 37.4 | element 8, conic |
| 16 | 16.313 | 0.772 | air | conic |
| 17 | 5.898 | 0.501 | 1.546 / 56 | element 9, conic |
| 18 | 2.015 | 0.37 | air | conic |
| 19 | infinity | 0.11 | 1.518 / 64.2 |  |
| 20 | infinity | 0.792 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 7 | -94.953 |
| 8 | 94.9983 |
| 9 | 24.059 |
| 10 | -8.4366 |
| 11 | -29.5969 |
| 12 | -85.9421 |
| 13 | -4.3972 |
| 14 | -34.259 |
| 15 | -41.524 |
| 16 | 11.8947 |
| 17 | -78.849 |
| 18 | -6.9928 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.878 | mm | 0.0275 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.261 | mm | 0.0501 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 93.827 | mm | 0.751 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.353 | mm | 0.115 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 721.559 | mm | 5.77 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -45.039 | mm | 0.36 | printed | TABLE-US-00010 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 60.013 | mm | 0.48 | printed | TABLE-US-00010 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.904 | mm | 0.0712 | printed | TABLE-US-00010 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -897.221 | mm | 7.18 | printed | TABLE-US-00010 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.869 | mm | 0.047 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
