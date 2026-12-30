# Miniature camera lens, 6 elements, 1.407 mm, f/1.43

- lens: US10838178B2/table-23
- source: US10838178B2
- example: Table 12-1, TABLE-US-00023 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.407
- f_number: 1.43
- half_field_deg: 103
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.407 mm at f/1.43, with a half field of 103 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.43 (focal length divided by entrance pupil diameter).
- Half field: 103 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.909 | 1.5 | 1.7725 / 49.62 | element 1 |
| 2 | 5.645 | 2.612 | air |  |
| 3 | 5000.000 | 0.71 | 1.544 / 55.5 | element 2, asphere |
| 4 | 2.830 | 2.878 | air | asphere |
| 5 | -5.137 | 2 | 1.64 / 23.5 | element 3, asphere |
| 6 | -3.603 | 1.926 | air | asphere |
| 7 | infinity | 0.85 | air | stop |
| 8 | 4.604 | 1.7 | 1.544 / 55.5 | element 4, asphere |
| 9 | -2.975 | 0.224 | air | asphere |
| 10 | -5.530 | 0.64 | 1.64 / 23.5 | element 5, asphere |
| 11 | 2.752 | 0.308 | air | asphere |
| 12 | 3.339 | 2.9 | 1.59201 / 67.02 | element 6, asphere |
| 13 | -3.082 | 0.16 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 1.898 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.1346E-03 | -1.5902E-04 | 1.2542E-06 | 5.3177E-08 | 0 |
| 4 | 0 | 5.6022E-03 | -1.5964E-04 | -1.434E-05 | 3.9426E-05 | -6.8962E-06 |
| 5 | 0 | -4.505E-03 | 3.8933E-04 | -1.7346E-04 | 1.3536E-05 | 0 |
| 6 | 0 | 6.0523E-04 | 1.4028E-04 | -1.799E-05 | 2.4343E-06 | 0 |
| 8 | 0 | 2.7048E-03 | -1.0313E-04 | 1.7257E-04 | -1.3905E-05 | 0 |
| 9 | 0 | 2.3799E-02 | -6.2918E-03 | 1.5517E-03 | -1.4574E-04 | 0 |
| 10 | 0 | -2.0156E-03 | -5.922E-03 | 1.344E-03 | -1.3783E-04 | 0 |
| 11 | 0 | -2.1565E-02 | 4.2991E-04 | 3.1232E-05 | -2.0325E-05 | 0 |
| 12 | 0 | -9.8439E-03 | 6.6088E-05 | 7.1416E-05 | -6.8059E-06 | 0 |
| 13 | 0 | 5.4562E-03 | 5.6331E-04 | -3.7914E-05 | 1.3595E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.407 | mm | 0.00563 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A6 of surface 5 is 3.8933E-04, the patent text has -3.8933E-04. Only so do the
  rays of the whole field meet (blur at the edge 89 before, 4 micrometers after).
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
