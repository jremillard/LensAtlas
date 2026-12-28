# Miniature camera lens, 5 elements, 2.91 mm, f/2.2

- lens: US8649113B1/table-27
- source: US8649113B1
- example: Table 27, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.91
- f_number: 2.2
- half_field_deg: 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.91 mm at f/2.2, with a
half field of 42.9 degrees.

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
- Half field: 42.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air | stop |
| 2 | 2.674 | 0.315 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.499 | 0.04 | air | asphere |
| 4 | 1.825 | 0.571 | 1.544 / 55.9 | element 2, asphere |
| 5 | -18.189 | 0.252 | air | asphere |
| 6 | -56.866 | 0.296 | 1.634 / 23.8 | element 3, asphere |
| 7 | 4.061 | 0.302 | air | asphere |
| 8 | -2.255 | 0.692 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.865 | 0.05 | air | asphere |
| 10 | 2.349 | 0.701 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.831 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.185 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -31.936 | 1.1162E-01 | -4.2468E-01 | 5.6983E-01 | -8.1041E-01 | 3.9794E-01 | -3.2414E-02 |
| 3 | -1.4407 | -3.7012E-01 | -2.7624E-03 | -3.2361E-01 | 5.6868E-01 | -2.9765E-01 | 1.1884E-01 |
| 4 | -4.7833 | -1.6558E-01 | -9.1538E-02 | 5.8324E-02 | -4.8841E-01 | 8.2299E-01 | -3.3913E-01 |
| 5 | 50 | -1.3017E-01 | -1.2298E-01 | 1.1298E-01 | -6.2331E-01 | 6.7977E-01 | -2.0547E-01 |
| 6 | 50 | -4.2215E-01 | -1.1302E-01 | -1.8857E-01 | 6.6734E-01 | -3.0024E-01 | 0 |
| 7 | -32.279 | -1.1991E-01 | -1.048E-01 | 1.6509E-01 | -3.9646E-02 | -1.3425E-02 | 0 |
| 8 | -2.4102 | 1.0836E-01 | 3.3743E-02 | -2.5927E-01 | 2.6518E-01 | -1.1312E-01 | 1.4282E-02 |
| 9 | -2.4902 | -1.81E-01 | 2.0881E-01 | -1.7202E-01 | 6.9875E-02 | 7.7178E-03 | -6.1372E-03 |
| 10 | -24.488 | -6.1605E-02 | -1.3294E-03 | 7.1151E-03 | -1.1342E-03 | -7.4951E-05 | 1.9328E-05 |
| 11 | -4.2957 | -7.6786E-02 | 3.1736E-02 | -9.649E-03 | 1.6144E-03 | -1.3022E-04 | 3.4925E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.91 | mm | 0.0116 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -192.78 | mm | 1.54 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.68 | mm | 0.0134 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.97 | mm | 0.0478 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.19 | mm | 0.0175 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.87 | mm | 0.023 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 3.07983): R 1.825 / -18.189 with n 1.544 gives f2 =
  3.08, the printed 1.68 does not fit the table.
