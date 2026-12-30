# Miniature camera lens, 6 elements, 1.05 mm, f/2.02

- lens: US10838178B2/table-9
- source: US10838178B2
- example: Table 5-1, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.05
- f_number: 2.02
- half_field_deg: 105
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.05 mm at f/2.02, with a half field of 105 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.02 (focal length divided by entrance pupil diameter).
- Half field: 105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.476 | 1.3 | 1.65844 / 50.86 | element 1 |
| 2 | 3.500 | 1.902 | air |  |
| 3 | 11.914 | 0.56 | 1.544 / 55.5 | element 2, asphere |
| 4 | 1.360 | 1.391 | air | asphere |
| 5 | -3.316 | 1.6 | 1.64 / 23.5 | element 3, asphere |
| 6 | -2.052 | 0.626 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 2.883 | 1.235 | 1.544 / 55.5 | element 4, asphere |
| 9 | -1.533 | 0.088 | air | asphere |
| 10 | -2.308 | 0.48 | 1.64 / 23.5 | element 5, asphere |
| 11 | 1.498 | 0.04 | air | asphere |
| 12 | 1.980 | 1.455 | 1.544 / 55.5 | element 6, asphere |
| 13 | -1.859 | 0.932 | air | asphere |
| 14 | infinity | 1 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.991E-03 | 3.3835E-04 | 9.6595E-06 |
| 4 | -0.27068 | -2.0649E-02 | 7.8867E-03 | -6.8378E-03 |
| 5 | 0 | -3.4699E-02 | -1.2735E-02 | 5.5749E-03 |
| 6 | 0 | 1.0443E-02 | 1.7428E-03 | 1.0943E-03 |
| 8 | 0 | 2.0555E-02 | 3.9139E-02 | -4.0377E-02 |
| 9 | 0 | 1.3558E-01 | -1.2554E-01 | 2.1581E-03 |
| 10 | 0 | -4.6074E-02 | -1.0522E-01 | -3.2037E-02 |
| 11 | 0 | -1.549E-01 | 2.1779E-02 | -2.4482E-02 |
| 12 | 0 | -3.0697E-02 | -1.6774E-02 | 1.5413E-03 |
| 13 | 0 | 3.8191E-02 | -1.3675E-02 | 1.7713E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.05 | mm | 0.0042 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
