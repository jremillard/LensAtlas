# Camera lens, 5 elements, 17 mm, f/3.4

- lens: US11822060B2/table-1
- source: US11822060B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17
- f_number: 3.4
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Camera module and portable
terminal". It has 5 elements and 10 aspheric surfaces. The focal length is 17 mm at f/3.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.62.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 2.525 | 1.723 / 29.5 |  |
| 3 | infinity | 2.525 | 1.723 / 29.5 |  |
| 4 | infinity | 1 | air |  |
| 5 | 4.54 | 1.968 | 1.537 / 55.7 | element 1, asphere |
| 6 | -11.6 | 0.058 | air | asphere |
| 7 | 321.87 | 1.03 | 1.621 / 26 | element 2, asphere |
| 8 | 3.51 | 1.252 | air | asphere |
| 9 | 4.11 | 1.074 | 1.679 / 19.2 | element 3, asphere |
| 10 | 12.66 | 0.1 | air | asphere |
| 11 | 10.14 | 0.447 | 1.621 / 26 | element 4, asphere |
| 12 | 2.75 | 1.342 | air | asphere |
| 13 | 6.25 | 0.804 | 1.547 / 56.1 | element 5, asphere |
| 14 | 27.56 | 7.567 | air | asphere |
| 15 | infinity | 0.188 | 1.519 / 64.2 |  |
| 16 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -1.68631 | -3.7E-04 | 1E-05 | 0 | 0 | 0 |
| 6 | -3.34166 | -1.05E-03 | 3E-05 | 0 | 0 | 0 |
| 7 | -100 | 2.04E-03 | -2.1E-04 | 0 | 0 | 0 |
| 8 | -0.9279 | 4.54E-03 | -5E-05 | 2E-05 | 0 | 0 |
| 9 | -0.93164 | 3.83E-03 | -3.4E-04 | 1E-05 | 0 | 0 |
| 10 | -5.00987 | 4.22E-03 | -5.3E-04 | 5E-05 | 0 | 0 |
| 11 | 2.54991 | 3.66E-03 | 9E-05 | -8E-05 | 2E-05 | 0 |
| 12 | -1.09767 | 8.36E-03 | -5.8E-04 | -2.2E-04 | -4E-05 | 3E-05 |
| 13 | -1.62797 | 7.42E-03 | -3E-04 | -1.3E-04 | -2E-05 | 0 |
| 14 | -22.9438 | 5.35E-03 | 1.7E-04 | -5E-05 | -3E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17 | mm | 0.068 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
- Equation 1 shows (1+K), but the printed K values only give a corrected lens when read as 1+K, so
  they are kept as converted (K−1).
- Field: calculated from the printed ratio of the total length to the image height, 6.3023.
- Index: the patent does not say for which light it is. All 6 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
