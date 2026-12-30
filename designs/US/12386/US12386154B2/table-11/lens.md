# Camera lens, 4 elements, 18 mm

- lens: US12386154B2/table-11
- source: US12386154B2
- example: Table 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18
- f_number: not given
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 18 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 2.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.5295 | 1.4 | 1.537 / 55.7 | element 1, asphere |
| 2 | 71.2541 | 0.3 | air | asphere |
| 3 | 33.5535 | 0.6 | 1.668 / 20.4 | element 2, asphere |
| 4 | 36.8741 | 0.2 | air | asphere |
| 5 | 15.2751 | 0.6 | 1.546 / 56 | element 3, asphere |
| 6 | 38.068 | 0.15 | air | asphere |
| 7 | 5.7571 | 0.5 | 1.668 / 20.4 | element 4, asphere |
| 8 | 3.7105 | 1 | air | asphere |
| 9 | infinity | 2 | 1.519 / 64.2 |  |
| 10 | infinity | 3.111 | 1.519 / 64.2 |  |
| 11 | infinity | 2.9 | 1.519 / 64.2 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 2.9 | 1.519 / 64.2 |  |
| 14 | infinity | 3.8 | 1.519 / 64.2 |  |
| 15 | infinity | 2.44 | 1.519 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.21 | 1.519 / 64.2 |  |
| 18 | infinity | 0.096 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.248 | -1.73E-04 | -5.53E-06 | 2.41E-08 | 1.2E-08 | -2.96E-09 | -1.13E-09 | -1.85E-10 |
| 2 | -99 | 7.97E-05 | -3.86E-07 | -4.04E-07 | -6.08E-08 | -6.02E-09 | -2.54E-10 | 7.9E-11 |
| 3 | -99 | -6.5E-05 | -1.79E-06 | 8.54E-08 | 5.37E-08 | 1.32E-08 | 2.52E-09 | 3.7E-10 |
| 4 | -99 | 4.54E-05 | 3.17E-06 | 5.13E-07 | 6.01E-08 | 3.68E-09 | -5.61E-10 | -2.71E-10 |
| 5 | 1.05 | 2.93E-05 | 5.38E-06 | 1.55E-07 | 9.56E-09 | 6.85E-09 | 2.24E-09 | 5.21E-10 |
| 6 | -99 | -7.44E-05 | -7.12E-06 | 1.93E-07 | 8.31E-08 | 8.13E-09 | -1.56E-10 | -3.15E-10 |
| 7 | 0.179 | -7.87E-07 | -7.08E-06 | -3.07E-06 | -6.91E-07 | -1.42E-07 | -3.09E-08 | -7.32E-09 |
| 8 | -0.0364 | -6.69E-05 | -1.8E-05 | -3.26E-06 | -1.19E-06 | -3.9E-07 | -1.03E-07 | -1.67E-08 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -8.75E-12 | 5.82E-12 |
| 2 | 3.67E-11 | 1.2E-11 |
| 3 | 2.27E-11 | -1.12E-11 |
| 4 | -6.11E-11 | -7.36E-12 |
| 5 | 1.08E-10 | 2.39E-11 |
| 6 | -1.51E-10 | -7.23E-11 |
| 7 | -1.8E-09 | -4.33E-10 |
| 8 | -3.82E-09 | -1.09E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.282 | mm | 0.106 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 519.879 | mm | 4.16 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 46.267 | mm | 0.37 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.311 | mm | 0.138 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 19.261 | mm | 0.077 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, focal
  lengths of the elements, aspheric terms.
- Field: the patent prints this height with the tables.
- Index: the patent does not say for which light it is. 3 of the 4 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
