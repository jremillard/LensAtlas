# Camera lens, 4 elements, 18 mm

- lens: US12386154B2/table-1
- source: US12386154B2
- example: Table 1, TABLE-US-00001 in text.md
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
- Field: image heights up to 2.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.3057 | 1.4 | 1.537 / 55.7 | element 1, asphere |
| 2 | 167.727 | 0.3 | air | asphere |
| 3 | 429.758 | 0.6 | 1.668 / 20.4 | element 2, asphere |
| 4 | 54.126 | 0.2 | air | asphere |
| 5 | 4.7978 | 0.6 | 1.546 / 56 | element 3, asphere |
| 6 | 6.3194 | 0.15 | air | asphere |
| 7 | 5.5711 | 0.5 | 1.62 / 25.9 | element 4, asphere |
| 8 | 3.3441 | 1 | air | asphere |
| 9 | infinity | 2.5 | 1.519 / 64.2 |  |
| 10 | infinity | 3 | 1.519 / 64.2 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 4 | 1.519 / 64.2 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 3 | 1.519 / 64.2 |  |
| 15 | infinity | 2.5 | 1.519 / 64.2 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.21 | 1.519 / 64.2 |  |
| 18 | infinity | 0.334 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.057 | -3.35E-05 | -1.02E-06 | 7.38E-08 | 2.42E-08 | 4.44E-09 | 6.15E-10 | 3.68E-11 |
| 2 | -1140 | 1.83E-05 | 4.04E-07 | -3.13E-08 | -1.39E-08 | -4.24E-09 | -9.97E-10 | -1.62E-10 |
| 3 | -2230 | -8.5E-06 | 2.89E-07 | 7.42E-08 | 1.71E-08 | 5.29E-09 | 1.47E-09 | 3.27E-10 |
| 4 | 22.5 | 1.03E-05 | 9.24E-07 | 2.94E-07 | 7.15E-08 | 1.23E-08 | 1.23E-09 | -1.36E-10 |
| 5 | -0.0161 | -2.37E-05 | -3.01E-06 | -8E-07 | -2.06E-07 | -4.49E-08 | -8.08E-09 | -1.04E-09 |
| 6 | -0.0167 | 2.65E-05 | 3.23E-06 | 8.21E-07 | 2.31E-07 | 5.56E-08 | 1.09E-08 | 1.38E-09 |
| 7 | -0.0336 | -3.47E-05 | -4.82E-06 | -1.25E-06 | -4.08E-07 | -1.27E-07 | -3.65E-08 | -9.98E-09 |
| 8 | -0.00263 | 1.34E-05 | -1.81E-05 | -8.03E-06 | -2.53E-06 | -7.13E-07 | -1.9E-07 | -4.13E-08 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.52E-11 | -8.19E-12 |
| 2 | -6.19E-12 | 8.24E-12 |
| 3 | 5.38E-11 | 3.62E-12 |
| 4 | -1.25E-10 | -4.77E-11 |
| 5 | 8.63E-12 | 7.06E-11 |
| 6 | -1.17E-10 | -1.72E-10 |
| 7 | -2.64E-09 | -6.95E-10 |
| 8 | -9.22E-09 | -1.11E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.161 | mm | 0.0973 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -92.715 | mm | 0.742 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 32.012 | mm | 0.256 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 18.044 | mm | 0.0722 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- Field: the patent prints this height with the tables.
- Index: the patent does not say for which light it is. 3 of the 5 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
