# Miniature camera lens, 5 elements, 4.26 mm, f/2.28

- lens: US9151931B1/embodiment-9
- source: US9151931B1
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.26
- f_number: 2.28
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 4.26 mm at f/2.28, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.308 | air | stop |
| 2 | 1.64 | 0.505 | 1.544 / 55.9 | element 1, asphere |
| 3 | 44.874 | 0.102 | air | asphere |
| 4 | 17.007 | 0.241 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.765 | 0.475 | air | asphere |
| 6 | -8.902 | 0.751 | 1.53 / 55.8 | element 3, asphere |
| 7 | -10.33 | 0.338 | air | asphere |
| 8 | 2.29 | 0.392 | 1.544 / 55.9 | element 4, asphere |
| 9 | infinity | 0.955 | air | asphere |
| 10 | -2.519 | 0.428 | 1.53 / 55.8 | element 5, asphere |
| 11 | 5.636 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.268 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.32741 | 2.8699E-04 | 6.5559E-03 | 1.2051E-04 | 4.6752E-03 | 6.5874E-03 | 4.1758E-03 | -9.2822E-03 |
| 3 | -1 | 3.3699E-03 | 1.8296E-02 | 1.0272E-02 | -1.1594E-02 | -1.2557E-03 | -9.0489E-03 | -1.1984E-02 |
| 4 | -1 | -2.6296E-02 | 6.1647E-02 | -2.2649E-02 | -4.3108E-02 | 2.5452E-03 | 1.52E-02 | -2.6291E-02 |
| 5 | 1.5555 | -3.9374E-03 | 6.4789E-02 | -1.3981E-02 | -2.8004E-03 | -1.263E-03 | -9.435E-03 | 1.7799E-02 |
| 6 | 12.505 | -1.2729E-01 | 1.293E-01 | -2.286E-01 | 1.0725E-01 | 1.6053E-01 | -2.4388E-01 | 1.0223E-01 |
| 7 | 24.551 | -2.7046E-01 | 2.5622E-01 | -3.7035E-01 | 3.8367E-01 | -2.4617E-01 | 8.4044E-02 | -1.1443E-02 |
| 8 | -8.0026 | -6.5216E-02 | 7.306E-02 | -1.044E-01 | 7.3587E-02 | -3.1191E-02 | 7.3414E-03 | -7.2716E-04 |
| 9 | 0 | 4.5282E-02 | -3.0939E-03 | -1.9231E-02 | 1.0761E-02 | -2.5984E-03 | 3.0454E-04 | -1.4356E-05 |
| 10 | -0.29051 | -5.4318E-02 | 3.5047E-02 | -3.9087E-03 | -6.0924E-04 | 2.0493E-04 | -2.0228E-05 | 7.2343E-07 |
| 11 | 2.0369 | -6.5725E-02 | 2.1209E-02 | -5.9471E-03 | 1.0318E-03 | -1.1884E-04 | 8.9608E-06 | -3.1145E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.26 | mm | 0.017 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.11 | mm | 0.0249 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.19 | mm | 0.0415 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -148.63 | mm | 1.19 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.21 | mm | 0.0337 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.23 | mm | 0.0258 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
