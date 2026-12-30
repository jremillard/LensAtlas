# Camera lens, 4 elements, 18 mm

- lens: US12386154B2/table-3
- source: US12386154B2
- example: Table 3, TABLE-US-00003 in text.md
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
| 1 | 6.1155 | 1.4 | 1.537 / 55.7 | element 1, asphere |
| 2 | 6680.474 | 0.3 | air | asphere |
| 3 | 137.211 | 0.6 | 1.668 / 20.4 | element 2, asphere |
| 4 | 253.331 | 0.2 | air | asphere |
| 5 | 5.0441 | 0.6 | 1.546 / 56 | element 3, asphere |
| 6 | 7.5884 | 0.15 | air | asphere |
| 7 | 7.4045 | 0.5 | 1.62 / 25.9 | element 4, asphere |
| 8 | 3.2403 | 1 | air | asphere |
| 9 | infinity | 2.5 | 1.519 / 64.2 |  |
| 10 | infinity | 5 | 1.519 / 64.2 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 5 | 1.519 / 64.2 |  |
| 13 | infinity | 2.5 | 1.519 / 64.2 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.21 | 1.519 / 64.2 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.121 | -8.37E-05 | 1.09E-06 | 2.61E-07 | -1.45E-08 | -8.59E-09 | -1.65E-09 | -2.35E-10 |
| 2 | 569000 | 3.53E-05 | -2.35E-06 | -8.66E-07 | -1.58E-07 | -2.62E-08 | -4.25E-09 | -6.45E-10 |
| 3 | -6040 | -4.45E-05 | -2.53E-06 | 2.12E-07 | 8.12E-08 | 1.63E-08 | 2.66E-09 | 3.37E-10 |
| 4 | 716 | 5.35E-05 | 8.37E-06 | 7.06E-07 | 6.3E-08 | 8.77E-09 | 1.79E-09 | 3.72E-10 |
| 5 | -0.0747 | -9.19E-05 | -2.72E-05 | -3.4E-06 | -4.37E-07 | -6.87E-08 | -1.24E-08 | -2.15E-09 |
| 6 | -0.142 | -4.4E-05 | 1.54E-05 | 1.67E-06 | 1.64E-07 | 3.27E-08 | 8.11E-09 | 1.07E-09 |
| 7 | 0.141 | 8.25E-05 | -1.23E-05 | -1.34E-06 | -1.48E-07 | -4.35E-08 | -1.34E-08 | -2.57E-09 |
| 8 | -0.0975 | -5.58E-04 | -5.44E-05 | -1.56E-05 | -3.94E-06 | -7.51E-07 | -1.01E-07 | 7.35E-10 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -3.14E-11 | -5.15E-12 |
| 2 | -7.84E-11 | -2.74E-12 |
| 3 | 1.33E-11 | -1.17E-11 |
| 4 | 6.49E-11 | 7.42E-12 |
| 5 | -2.8E-10 | 2E-12 |
| 6 | -3.02E-10 | -2.91E-10 |
| 7 | -7.57E-12 | 2.38E-10 |
| 8 | 2.8E-09 | 1.05E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.395 | mm | 0.0912 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 446.972 | mm | 3.58 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 25.419 | mm | 0.203 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 17.715 | mm | 0.0709 | printed | TABLE-US-00003 or the text next to it |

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
