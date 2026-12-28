# Miniature camera lens, 6 elements, 4.133 mm, f/2.2

- lens: US10613293B2/embodiment-2
- source: US10613293B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.133
- f_number: 2.2
- half_field_deg: 43.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.133 mm at f/2.2, with a half field of
43.48 degrees.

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
- Half field: 43.485 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 1.989 | 0.519 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 50.152 | 0.037 | air | 2 in the patent, asphere |
| 4 | 5.068 | 0.23 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 2.993 | 0.348 | air | 4 in the patent, asphere |
| 6 | -7.552 | 0.23 | 1.8929 / 20.36 | 5 in the patent, element 3, asphere |
| 7 | -16.838 | 0.133 | air | 6 in the patent, asphere |
| 8 | 15.638 | 0.577 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | 22.068 | 0.481 | air | 8 in the patent, asphere |
| 10 | 5.88 | 0.727 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.931 | 0.84 | air | 10 in the patent, asphere |
| 12 | -1.749 | 0.215 | 1.713 / 53.87 | 11 in the patent, element 6, asphere |
| 13 | 7.575 | 0.14 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.046223 | -2.9411E-03 | 3.3075E-03 | -2.7668E-02 | 1.1149E-02 | 5.7022E-03 | -1.0949E-02 | 0 |
| 3 | -100 | 8.625E-03 | -3.5007E-02 | 1.0132E-03 | 2.8522E-03 | 1.3387E-03 | -5.0355E-03 | -3.3805E-04 |
| 4 | 1.8966 | -7.5752E-03 | -1.8862E-02 | 1.1926E-02 | 8.8579E-03 | 3.2083E-04 | -6.2051E-04 | -6.7552E-04 |
| 5 | -0.1425 | -2.8141E-02 | -6.5583E-03 | -8.0172E-03 | -1.7902E-03 | 1.6949E-03 | 1.8291E-03 | -3.4216E-03 |
| 6 | 5.5167 | -1.476E-02 | -2.1066E-02 | -6.2765E-03 | -2.6548E-03 | -3.1085E-03 | -3.7424E-04 | 2.2668E-03 |
| 7 | 60.891 | -9.4938E-03 | 1.4678E-02 | 7.7526E-03 | 4.2097E-04 | 1.7706E-04 | -1.8883E-05 | 1.4619E-04 |
| 8 | -636.58 | -9.622E-02 | 3.9815E-02 | -1.6391E-03 | 1.2881E-04 | 1.1866E-03 | -1.4036E-04 | -3.6169E-04 |
| 9 | -381.27 | -1.0709E-01 | 1.289E-02 | -4.954E-03 | 1.2745E-03 | -6.2753E-04 | 1.4642E-05 | 1.6139E-04 |
| 10 | -9.638 | -2.6947E-02 | 5.0498E-03 | -3.022E-03 | 2.313E-04 | -1.3057E-05 | 3.3696E-06 | 6.4533E-07 |
| 11 | -0.48062 | 4.8257E-02 | 2.168E-03 | -1.7299E-03 | 2.108E-04 | 2.3089E-05 | -6.5425E-06 | 3.9286E-07 |
| 12 | -4.5998 | -3.548E-02 | 6.7222E-03 | 1.3428E-04 | -6.1387E-05 | -4.4008E-06 | 8.1611E-07 | -2.094E-08 |
| 13 | 4.3978 | -3.2435E-02 | 3.8454E-03 | -2.8634E-04 | 3.0719E-06 | -3.9249E-06 | 8.4948E-07 | -4.5913E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.133 | mm | 0.0165 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.485 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
