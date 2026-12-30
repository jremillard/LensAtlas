# Camera lens, 4 elements, 18 mm

- lens: US12386154B2/table-9
- source: US12386154B2
- example: Table 9, TABLE-US-00009 in text.md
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
| 1 | 6.5602 | 1.4 | 1.537 / 55.7 | element 1, asphere |
| 2 | 79.3679 | 0.3 | air | asphere |
| 3 | 97.9657 | 0.6 | 1.668 / 20.4 | element 2, asphere |
| 4 | 1122.997 | 0.2 | air | asphere |
| 5 | 25.4805 | 0.6 | 1.546 / 56 | element 3, asphere |
| 6 | 280.361 | 0.15 | air | asphere |
| 7 | 6.8578 | 0.5 | 1.668 / 20.4 | element 4, asphere |
| 8 | 4.1539 | 1 | air | asphere |
| 9 | infinity | 1.5 | 1.519 / 64.2 |  |
| 10 | infinity | 3 | 1.519 / 64.2 |  |
| 11 | infinity | 3.7 | 1.519 / 64.2 |  |
| 12 | infinity | 0.3 | air |  |
| 13 | infinity | 4 | 1.519 / 64.2 |  |
| 14 | infinity | 3.7 | 1.519 / 64.2 |  |
| 15 | infinity | 1.85 | 1.519 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.21 | 1.519 / 64.2 |  |
| 18 | infinity | 0.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.248 | -1.36E-04 | -9.94E-06 | -6.83E-07 | -4.67E-08 | -3.49E-09 | -2.51E-10 | -1.55E-11 |
| 2 | -526 | 7.07E-05 | 3.29E-06 | -6.52E-08 | -5.17E-08 | -9.82E-09 | -1.48E-09 | -1.86E-10 |
| 3 | -2870 | -2.79E-05 | -1.36E-07 | 3.07E-07 | 7.38E-08 | 1.2E-08 | 1.61E-09 | 1.7E-10 |
| 4 | -388000 | 3.67E-06 | -1.01E-06 | -2.13E-07 | -2.61E-08 | 9.62E-10 | 1.16E-09 | 2.66E-10 |
| 5 | 1.05 | 2.98E-05 | 3.93E-06 | 4.62E-07 | 7.92E-08 | 8.2E-09 | -4.76E-10 | -3.78E-10 |
| 6 | -201 | -7.58E-05 | -7.35E-06 | -6.77E-07 | -1.34E-07 | -2.66E-08 | -4.72E-09 | -1.09E-09 |
| 7 | 0.179 | 4.94E-05 | -3.32E-06 | -2.03E-06 | -4.73E-07 | -1.12E-07 | -3.03E-08 | -8.66E-09 |
| 8 | -0.0364 | -1.17E-04 | -2.82E-07 | 2.68E-06 | 2.31E-07 | -1.28E-07 | -7.78E-08 | -2.24E-08 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.29E-12 | -2.57E-12 |
| 2 | -9.4E-12 | 6.09E-12 |
| 3 | 1.15E-12 | -8.41E-12 |
| 4 | 2.23E-11 | -8.69E-12 |
| 5 | -5.21E-11 | 1.97E-11 |
| 6 | -4.27E-10 | -1.96E-10 |
| 7 | -2.49E-09 | -7.1E-10 |
| 8 | -7.21E-09 | -1.43E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.225 | mm | 0.106 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 160.555 | mm | 1.28 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 51.259 | mm | 0.41 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 19.66 | mm | 0.0786 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- Field: the patent prints this height with the tables.
- Index: the patent does not say for which light it is. 3 of the 4 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
