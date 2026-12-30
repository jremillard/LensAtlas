# Camera lens, 3 elements, 16 mm

- lens: US12386154B2/table-7
- source: US12386154B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- f_number: not given
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 3
elements and 6 aspheric surfaces. The focal length is 16 mm.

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
- Field: image heights up to 2.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.2689 | 1.4 | 1.537 / 55.7 | element 1, asphere |
| 2 | 35.4841 | 0.3 | air | asphere |
| 3 | 3.5988 | 0.6 | 1.546 / 56 | element 2, asphere |
| 4 | 5.875 | 0.15 | air | asphere |
| 5 | 3.7972 | 0.5 | 1.668 / 20.4 | element 3, asphere |
| 6 | 2.5753 | 1 | air | asphere |
| 7 | infinity | 2.5 | 1.519 / 64.2 |  |
| 8 | infinity | 5 | 1.519 / 64.2 |  |
| 9 | infinity | 0.5 | air |  |
| 10 | infinity | 5 | 1.519 / 64.2 |  |
| 11 | infinity | 2.5 | 1.519 / 64.2 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.21 | 1.519 / 64.2 |  |
| 14 | infinity | 0.097 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.00364 | -2.95E-06 | 5.35E-06 | 1.6E-06 | 3.26E-07 | 4.7E-08 | 2.66E-09 | -1.09E-09 |
| 2 | 0.174 | -3.24E-07 | 5.96E-06 | 1.5E-06 | 1.69E-07 | -1.79E-08 | -1.64E-08 | -5.8E-09 |
| 3 | -0.00516 | -1.28E-06 | -1.45E-05 | -5.1E-06 | -1.19E-06 | -2.21E-07 | -3.17E-08 | -2.57E-09 |
| 4 | 0.0513 | 2.3E-05 | 1.47E-05 | 4.68E-06 | 1.07E-06 | 1.89E-07 | 2.41E-08 | 9.61E-10 |
| 5 | -0.000675 | 5.64E-07 | -2.29E-06 | -1.82E-06 | -6.97E-07 | -2.35E-07 | -8.17E-08 | -2.87E-08 |
| 6 | -0.00707 | -1.07E-05 | -7.07E-05 | -3.4E-05 | -1.25E-05 | -3.84E-06 | -9.47E-07 | -1.53E-07 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.79E-10 | -9.72E-11 |
| 2 | -1.5E-09 | -2.87E-10 |
| 3 | 3.03E-10 | 1.6E-10 |
| 4 | -5.06E-10 | -1.29E-10 |
| 5 | -9.24E-09 | -2.24E-09 |
| 6 | -5.21E-09 | -9.11E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 19.717 | mm | 0.158 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.554 | mm | 0.124 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.322 | mm | 0.115 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 17.31 | mm | 0.0692 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Field: the patent prints this height with the tables.
- Index: the patent does not say for which light it is. 3 of the 4 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
