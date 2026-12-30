# Miniature camera lens, 4 elements, 2.1 mm, f/2.05

- lens: US8320061B2/table-1
- source: US8320061B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2.05
- half_field_deg: 37.425
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Hon Hai Precision Industry Co., Ltd. from the patent "Lens system having
wide-angle, high resolution, and large aperture". It has 4 elements and 8 aspheric surfaces. The
focal length is 2.1 mm at f/2.05, with a half field of 37.425 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.13 in front of surface 1.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 37.425 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.20 | 1.02 | 1.54 / 56.1 | element 1, asphere |
| 2 | -1.02 | 0.16 | air | asphere |
| 3 | -0.67 | 0.3 | 1.63 / 23.4 | element 2, asphere |
| 4 | -2.39 | 0.05 | air | asphere |
| 5 | -1.89 | 0.65 | 1.53 / 56.0 | element 3, asphere |
| 6 | -0.77 | 0.05 | air | asphere |
| 7 | 1.13 | 0.48 | 1.53 / 56.0 | element 4, asphere |
| 8 | 0.67 | 0.42 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 58.6 | filter or cover glass |
| 10 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -10.6809 | 6.34E-02 | -2.36E-02 | -4.712E-01 | 6.335E-01 | 0 |
| 2 | 0 | 3.39E-02 | 4.368E-01 | -7.526E-01 | 5.575E-01 | 0 |
| 3 | -0.5019 | 7.11E-02 | 1.1464E+00 | -1.5466E+00 | 1.1668E+00 | 0 |
| 4 | 3.6355 | -1.297E-01 | 3.096E-01 | -2.111E-01 | 8.16E-02 | -4.5E-04 |
| 5 | 0 | 8.06E-02 | -4.13E-02 | 8.98E-02 | -4.52E-02 | 0 |
| 6 | -0.8953 | 2.024E-01 | 3.68E-02 | -3.63E-02 | 1.53E-02 | 0 |
| 7 | -5.4234 | -5.29E-02 | -5.91E-02 | 5.53E-02 | -2.8E-02 | 0 |
| 8 | -3.277 | -1.549E-01 | 1.043E-01 | -4.78E-02 | 6.8E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.0392 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.534 for 1.53 / 56.0, 1.544 for 1.54 / 56.1
  the focal length is 2.1 mm and the rays meet; with the printed ones it is 2.133 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
