# Camera lens, 3 elements, 16 mm

- lens: US12386154B2/table-5
- source: US12386154B2
- example: Table 5, TABLE-US-00005 in text.md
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
| 1 | 8.0938 | 1.4 | 1.537 / 55.7 | element 1, asphere |
| 2 | 27.535 | 0.3 | air | asphere |
| 3 | 3.5912 | 0.6 | 1.546 / 56 | element 2, asphere |
| 4 | 6.1365 | 0.15 | air | asphere |
| 5 | 3.7308 | 0.5 | 1.668 / 20.4 | element 3, asphere |
| 6 | 2.5271 | 1 | air | asphere |
| 7 | infinity | 2.5 | 1.519 / 64.2 |  |
| 8 | infinity | 3 | 1.519 / 64.2 |  |
| 9 | infinity | 0.5 | air |  |
| 10 | infinity | 3 | 1.519 / 64.2 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 3 | 1.519 / 64.2 |  |
| 13 | infinity | 2.5 | 1.519 / 64.2 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.21 | 1.519 / 64.2 |  |
| 16 | infinity | 0.244 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0483 | -1.51E-05 | 1.16E-05 | 2.55E-06 | 3.65E-07 | 1.7E-08 | -1.05E-08 | -4.26E-09 |
| 2 | 1.66 | -1.14E-05 | 6.45E-06 | 1.44E-06 | -7.67E-08 | -1.31E-07 | -4.88E-08 | -1.19E-08 |
| 3 | -0.00785 | 6.94E-06 | -2.42E-05 | -8.36E-06 | -1.78E-06 | -2.74E-07 | -2.5E-08 | 7.92E-10 |
| 4 | -0.00421 | 2.71E-05 | 2.36E-05 | 6.55E-06 | 1.13E-06 | 8.54E-08 | -2.27E-08 | -1E-08 |
| 5 | 0.003 | -8.95E-06 | -1.4E-05 | -5.49E-06 | -1.64E-06 | -4.49E-07 | -1.24E-07 | -3.26E-08 |
| 6 | -0.00973 | -1.62E-06 | -1.08E-04 | -5.37E-05 | -1.87E-05 | -5.02E-06 | -8.43E-07 | 6.31E-08 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -7.5E-10 | 1.1E-10 |
| 2 | -1.68E-09 | 2.42E-10 |
| 3 | 2.57E-10 | -5.23E-10 |
| 4 | -6.3E-10 | 1.38E-09 |
| 5 | -5.04E-09 | 2.54E-09 |
| 6 | 5.86E-08 | -2.77E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 20.818 | mm | 0.167 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.629 | mm | 0.117 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.06 | mm | 0.112 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 16.956 | mm | 0.0678 | printed | TABLE-US-00005 or the text next to it |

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
