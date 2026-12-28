# Miniature camera lens, 5 elements, 3.75 mm, f/2.4

- lens: USRE47270E/example-3
- source: USRE47270E
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.4
- half_field_deg: 33.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.75 mm at f/2.4, with a half field of 33.7 degrees.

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
- Half field: 33.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.469 | 0.529 | 1.5346 / 56 | element 1, stop, asphere |
| 2 | 17.604 | 0.057 | air | asphere |
| 3 | 5.107 | 0.311 | 1.6142 / 25.6 | element 2, asphere |
| 4 | 1.967 | 0.416 | air | asphere |
| 5 | 17.45 | 0.397 | 1.5346 / 56 | element 3, asphere |
| 6 | -30.875 | 0.475 | air | asphere |
| 7 | -4.948 | 0.355 | 1.5346 / 56 | element 4, asphere |
| 8 | -5.213 | 0.1 | air | asphere |
| 9 | 1.293 | 0.6 | 1.5346 / 56 | element 5, asphere |
| 10 | 1.078 | 0.23 | air | asphere |
| 11 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 12 | infinity | 0.679 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.828E-03 | -3.6E-02 | 9.073E-02 | -1.009E-01 | 0 | 0 | 0 |
| 2 | 0 | -3.033E-01 | 7.653E-01 | -9.313E-01 | 4.154E-01 | 0 | 0 | 0 |
| 3 | 0 | -3.902E-01 | 1.046E+00 | -1.308E+00 | 6.546E-01 | 0 | 0 | 0 |
| 4 | 0 | -1.685E-01 | 5.385E-01 | -6.571E-01 | 3.751E-01 | 0 | 0 | 0 |
| 5 | 0 | -2.018E-01 | 1.608E-01 | -1.86E-01 | 1.964E-01 | -4.17E-02 | -8.252E-02 | 7.45E-02 |
| 6 | 0 | -1.444E-01 | 7.709E-02 | -2.736E-01 | 5.001E-01 | -4.125E-01 | 1.604E-01 | -1.293E-02 |
| 7 | 0 | 3.633E-01 | -4.604E-01 | 3.078E-01 | -1.143E-01 | -4.492E-03 | 1.475E-02 | -2.511E-03 |
| 8 | 0 | 8.745E-02 | 3.309E-02 | -7.145E-02 | 3.112E-02 | -7.667E-03 | 1.606E-03 | -2.108E-04 |
| 9 | -1.169 | -4.523E-01 | 2.282E-01 | -5.435E-02 | 2.186E-03 | 1.437E-03 | -1.637E-04 | -1.044E-05 |
| 10 | -3.124 | -2.106E-01 | 1.146E-01 | -4.588E-02 | 1.135E-02 | -1.663E-03 | 1.403E-04 | -6.224E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
