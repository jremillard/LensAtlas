# Miniature camera lens, 6 elements, 3.82 mm, f/2.1

- lens: US10288847B1/embodiment-2
- source: US10288847B1
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- f_number: 2.1
- half_field_deg: 38.27
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.82 mm at f/2.1, with a half field of
38.27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.275 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 2.2736 | 0.23 | 1.8052 / 25.46 | 1 in the patent, element 1, asphere |
| 3 | 1.5218 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.4546 | 0.551 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -8.3284 | 0.581 | air | 4 in the patent, asphere |
| 6 | -10.4949 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -132.6813 | 0.259 | air | 6 in the patent, asphere |
| 8 | -1.1709 | 0.407 | 1.5449 / 55.93 | 7 in the patent, element 4, asphere |
| 9 | -1.846 | 0.03 | air | 8 in the patent, asphere |
| 10 | 2.3673 | 0.761 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.5848 | 0.602 | air | 10 in the patent, asphere |
| 12 | -2.8182 | 0.35 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 2.0523 | 0.225 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.2621 | -3.1023E-02 | -1.6426E-02 | -1.8543E-02 | -1.0051E-01 | 2.1601E-01 | -1.8051E-01 | 5.8114E-02 |
| 3 | -9.0567 | 5.2055E-03 | 4.625E-02 | -2.905E-01 | 3.6879E-01 | -3.1703E-01 | 1.7295E-01 | -4.0462E-02 |
| 4 | -9.3097 | 1.2477E-01 | 3.1457E-02 | -1.1026E-01 | 1.2234E-01 | -5.9847E-02 | 3.1589E-02 | -1.5531E-02 |
| 5 | 66.41 | -2.7569E-02 | 3.3801E-02 | 2.7468E-02 | -2.9917E-02 | 2.6134E-01 | -3.7486E-01 | 1.622E-01 |
| 6 | 98.822 | -2.7183E-01 | -5.4804E-02 | 1.4501E-01 | -4.5652E-02 | 3.7673E-03 | 3.6989E-02 | -3.3482E-02 |
| 7 | -76.33 | -1.8017E-01 | 2.7279E-02 | 1.2334E-04 | 1.2094E-02 | -7.6207E-04 | -1.4211E-03 | 3.4595E-03 |
| 8 | -0.41608 | 4.0704E-01 | -2.6179E-01 | 5.5014E-02 | 1.0542E-02 | -9.5679E-03 | -1.5861E-02 | 1.3253E-02 |
| 9 | -8.8648 | -3.7415E-02 | -1.2717E-02 | 5.4912E-03 | -5.4645E-03 | -2.0607E-03 | 9.3432E-04 | 5.0584E-04 |
| 10 | 0.65108 | -9.8562E-02 | 3.1424E-02 | -1.7513E-02 | 2.7266E-03 | 5.0141E-05 | -5.8889E-05 | -3.0313E-06 |
| 11 | 0.62266 | 8.6333E-02 | -3.2216E-02 | 4.0282E-03 | 3.7922E-04 | 2.0849E-05 | -8.0094E-07 | -7.9753E-07 |
| 12 | -0.24184 | -8.6194E-02 | 2.039E-02 | 1.4017E-03 | -2.2993E-04 | -2.575E-05 | -2.9089E-06 | -5.3957E-07 |
| 13 | -12.665 | -5.3527E-02 | 1.257E-02 | -1.1738E-03 | -3.7089E-05 | 2.6704E-06 | 2.1332E-06 | -2.1053E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.275 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
