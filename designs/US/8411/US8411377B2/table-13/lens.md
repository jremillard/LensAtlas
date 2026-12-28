# Miniature camera lens, 4 elements, 3.68 mm, f/3

- lens: US8411377B2/table-13
- source: US8411377B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: 3
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
photographing". It has 4 elements and 8 aspheric surfaces. The focal length is 3.68 mm at f/3, with
a half field of 36.9 degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.062 | air | stop |
| 2 | 2.31113 | 0.479 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.83284 | 0.095 | air | asphere |
| 4 | 1.90061 | 0.415 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.98526 | 0.588 | air | asphere |
| 6 | 30.8642 | 1.039 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.23645 | 0.08 | air | asphere |
| 8 | 9.0515 | 0.644 | 1.634 / 23.8 | element 4, asphere |
| 9 | 1.60913 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.689 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0260709 | -1.44255E-02 | 7.9473E-02 | 2.53523E-01 | -8.97955E-01 | 7.02222E-01 | 3.32559E-01 | -7.53066E-01 |
| 3 | 5.79947 | -5.04012E-01 | 5.7787E-01 | 2.18875E-02 | -8.91077E-01 | 3.36404E-01 | 2.83737E-02 | 1.59856E-02 |
| 4 | -0.95888 | -6.83135E-01 | 2.73458E-01 | 4.46726E-01 | -5.33363E-01 | -5.43744E-01 | -1.5114E-02 | 5.55549E-01 |
| 5 | -2.36126 | -2.17306E-01 | -1.49932E-01 | 3.83983E-01 | -1.86991E-01 | 4.79017E-02 | -2.80918E-01 | 2.22999E-01 |
| 6 | -1 | -4.79108E-02 | 2.2403E-01 | -3.69992E-01 | 2.29079E-01 | -5.29993E-02 | -6.16274E-03 | 4.97378E-03 |
| 7 | -0.87253 | 5.48451E-02 | 5.04545E-02 | -1.39713E-01 | 9.18406E-02 | -2.68798E-03 | -2.6473E-02 | 9.16118E-03 |
| 8 | 7.79097 | -9.46059E-02 | -3.97689E-02 | 5.41886E-03 | 2.06539E-03 | 2.07334E-04 | 2.45773E-04 | -7.09115E-06 |
| 9 | -4.08006 | -1.26397E-01 | 3.52907E-02 | -7.60679E-03 | 1.07684E-03 | 1.28284E-05 | -3.83889E-05 | 5.52726E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 17.42 | mm | 0.139 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 30.03 | mm | 0.24 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.21 | mm | 0.0177 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.19 | mm | 0.0255 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
