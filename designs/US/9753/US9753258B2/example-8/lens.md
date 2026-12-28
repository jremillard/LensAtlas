# Miniature camera lens, 6 elements, 6.69 mm, f/1.7

- lens: US9753258B2/example-8
- source: US9753258B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.69
- f_number: 1.7
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of seven
optical elements". It has 6 elements and 14 aspheric surfaces. The focal length is 6.69 mm at f/1.7,
with a half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.705 | air | stop |
| 2 | 3.172 | 0.96 | 1.544 / 55.57 | element 1, asphere |
| 3 | 99 | 0.15 | air | asphere |
| 4 | 3.826 | 0.311 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.399 | 0.673 | air | asphere |
| 6 | 11.979 | 0.919 | 1.535 / 55.66 | element 3, asphere |
| 7 | -32.041 | 0.05 | air | asphere |
| 8 | -25.29 | 0.718 | 1.614 / 25.58 | element 4, asphere |
| 9 | 27.962 | 0.472 | air | asphere |
| 10 | -13.331 | 0.728 | 1.535 / 55.66 | element 5, asphere |
| 11 | -2.924 | 0.03 | air | asphere |
| 12 | infinity | 1.2 | 1.535 / 55.66 | asphere |
| 13 | infinity | 0.588 | air | asphere |
| 14 | -99 | 0.664 | 1.535 / 55.66 | element 6, asphere |
| 15 | 2.965 | 0.34 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.696 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.433E-03 | -6.158E-04 | 2.641E-04 | -1.513E-05 | 0 | 0 | 0 |
| 3 | 0 | 1.677E-03 | 1.392E-03 | -2.509E-04 | 5.799E-07 | 0 | 0 | 0 |
| 4 | 0 | -3.749E-02 | 1.283E-02 | -2.525E-03 | 1.587E-04 | 0 | 0 | 0 |
| 5 | 0 | -4.502E-02 | 1.368E-02 | -2.961E-03 | 2.885E-04 | -3.652E-06 | 0 | 0 |
| 6 | 0 | -2.79E-03 | -1.851E-03 | 2.349E-04 | -8.988E-05 | 0 | 0 | 0 |
| 7 | 0 | -5.335E-03 | -2.975E-03 | 4.844E-05 | -1.22E-05 | 0 | 0 | 0 |
| 8 | 0 | -1.572E-02 | 1.064E-04 | 2.704E-04 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.262E-02 | 2.755E-05 | 1.779E-04 | 0 | 0 | 0 | 0 |
| 10 | 0 | -3.529E-03 | 2.704E-03 | -9.42E-04 | 7.961E-05 | 0 | 0 | 0 |
| 11 | -2.13 | 4.523E-03 | 1.639E-03 | -5.554E-04 | 4.238E-05 | 0 | 0 | 0 |
| 12 | 0 | 7.035E-03 | -8.002E-04 | -9.971E-04 | 3.042E-04 | -4.121E-05 | 2.055E-06 | 0 |
| 13 | 0 | 1.021E-02 | -4.684E-03 | 8.945E-04 | -1.131E-04 | 8.819E-06 | -3.843E-07 | 7.255E-09 |
| 14 | 0 | -2.533E-02 | 1.013E-03 | 3.874E-04 | -5.226E-05 | 2.669E-06 | -5.735E-08 | 3.54E-10 |
| 15 | -6.123 | -1.954E-02 | 2.462E-03 | -2.256E-04 | 1.384E-05 | -4.734E-07 | 6.592E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.69 | mm | 0.0268 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
