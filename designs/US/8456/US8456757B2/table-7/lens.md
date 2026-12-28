# Miniature camera lens, 5 elements, 4.22 mm, f/2.5

- lens: US8456757B2/table-7
- source: US8456757B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 2.5
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.22 mm at f/2.5, with a
half field of 34.1 degrees.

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
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.244 | air | stop |
| 2 | 1.53212 | 0.608 | 1.544 / 55.9 | element 1, asphere |
| 3 | -14.8588 | 0.118 | air | asphere |
| 4 | -5.5182 | 0.265 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.29337 | 0.104 | air | asphere |
| 6 | 1.59322 | 0.299 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.34215 | 0.69 | air | asphere |
| 8 | -6.166 | 0.877 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.08208 | 0.431 | air | asphere |
| 10 | -1.04386 | 0.32 | 1.535 / 56.3 | element 5, asphere |
| 11 | -15.748 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.532692 | 2.07819E-02 | 2.02691E-02 | -2.43208E-02 | 4.98362E-02 | -3.74048E-02 | -1.3033E-03 |
| 3 | -1 | 1.14874E-01 | -8.36693E-02 | 3.50301E-02 | -1.17136E-01 | 7.05222E-02 | -2.77194E-02 |
| 4 | -52.2131 | 2.00311E-01 | -1.97508E-01 | 5.34796E-02 | -8.67911E-02 | 5.15597E-02 | -1.04289E-02 |
| 5 | -29.1791 | 2.35787E-01 | -1.30128E-01 | 3.22676E-02 | 2.37431E-02 | -2.05606E-02 | 3.12333E-02 |
| 6 | -12.8702 | 7.86979E-02 | -1.09142E-01 | 8.14214E-02 | -1.74749E-02 | -1.06986E-03 | -7.07391E-06 |
| 7 | -11.4269 | 3.84993E-02 | -1.81995E-02 | -2.59908E-02 | 2.83792E-02 | 1.3464E-02 | -1.2022E-02 |
| 8 | -10.9838 | -8.13747E-02 | 4.02602E-02 | 8.04873E-03 | -1.32145E-02 | 2.65699E-04 | 1.20841E-03 |
| 9 | -0.834184 | 8.33686E-02 | -3.52014E-02 | 3.64187E-02 | -9.02731E-03 | -1.03096E-04 | 1.04648E-04 |
| 10 | -2.43008 | 8.05382E-02 | -3.32655E-02 | 7.37456E-03 | -6.83008E-04 | 1.53919E-05 | -1.59129E-06 |
| 11 | -1 | 2.19409E-02 | -1.97039E-02 | 4.06189E-03 | -3.56281E-04 | -2.84646E-05 | 5.53045E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.59 | mm | 0.0207 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.52 | mm | 0.0202 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.8 | mm | 0.0544 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.27 | mm | 0.0182 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.11 | mm | 0.0169 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
