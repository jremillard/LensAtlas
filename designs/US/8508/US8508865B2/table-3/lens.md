# Miniature camera lens, 4 elements, 3.723 mm, f/2.4

- lens: US8508865B2/table-3
- source: US8508865B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.723
- f_number: 2.4
- half_field_deg: 31.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Japan R D Center from the patent "Imaging lens". It has
4 elements and 8 aspheric surfaces. The focal length is 3.723 mm at f/2.4, with a half field of 31.1
degrees.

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
- Half field: 31.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 1.605 | 0.586 | 1.544 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -6.534 | 0.051 | air | 2 in the patent, asphere |
| 4 | 38.164 | 0.329 | 1.64 / 23.4 | 3 in the patent, element 2, asphere |
| 5 | 2.366 | 0.821 | air | 4 in the patent, asphere |
| 6 | -2.277 | 0.568 | 1.544 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.846 | 0.085 | air | 6 in the patent, asphere |
| 8 | 3.636 | 0.395 | 1.544 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.857 | 0.5 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.517 / 64.17 | 9 in the patent |
| 11 | infinity | 0.745 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.89033 | 1.9453E-03 | -2.4431E-03 | -3.2967E-02 | -1.3737E-02 | 0 |
| 3 | -266.36 | -4.5824E-02 | -1.1583E-01 | 1.905E-01 | -7.3373E-02 | 0 |
| 4 | 0 | 8.5633E-02 | -3.1474E-01 | 5.0782E-01 | -1.7919E-01 | 0 |
| 5 | 4.6495 | 2.5198E-02 | -1.403E-01 | 1.6078E-01 | -4.0582E-02 | 0 |
| 6 | -0.9218 | 2.1463E-02 | -1.2391E-01 | 1.1371E-01 | -7.6085E-02 | 2.0673E-02 |
| 7 | -4.0477 | -1.2639E-01 | 3.1258E-02 | -3.9581E-03 | 1.9245E-02 | -5.383E-03 |
| 8 | 0.46006 | -2.0905E-01 | 6.7416E-02 | 5.9291E-03 | -8.0997E-03 | 1.2411E-03 |
| 9 | -6.3958 | -1.265E-01 | 5.1304E-02 | -1.6833E-02 | 3.4249E-03 | -3.4017E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.723 | mm | 0.0149 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
