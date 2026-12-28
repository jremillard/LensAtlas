# Miniature camera lens, 5 elements, 2.613 mm, f/2

- lens: US10921558B2/table-5
- source: US10921558B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.613
- f_number: 2
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Apple Inc. from the patent "Wide field of view five element lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.613 mm at f/2, with a half field
of 44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.525 / 54.5 |  |
| 2 | -194 | 0.15 | air |  |
| 3 | infinity | 0.093 | air | stop |
| 4 | infinity | -0.093 | air |  |
| 5 | 1.644 | 0.475 | 1.545 / 56 | element 1, asphere |
| 6 | 14.907 | 0.331 | air | asphere |
| 7 | -13.821 | 0.308 | 1.678 / 19.5 | element 2, asphere |
| 8 | 8.973 | 0.094 | air | asphere |
| 9 | -3.585 | 0.683 | 1.545 / 56 | element 3, asphere |
| 10 | -1.021 | 0.132 | air | asphere |
| 11 | 5.795 | 0.351 | 1.661 / 20.4 | element 4, asphere |
| 12 | 2.521 | 0.181 | air | asphere |
| 13 | 1.019 | 0.304 | 1.545 / 56 | element 5, asphere |
| 14 | 0.683 | 0.463 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -6.24275E-02 | 2.23284E-01 | -1.63066E+00 | 4.40169E+00 | -6.56826E+00 | 3.40374E+00 | 0 |
| 6 | 0 | -1.37057E-01 | -4.23746E-01 | 2.19635E+00 | -9.80697E+00 | 2.2444E+01 | -2.68699E+01 | 1.29431E+01 |
| 7 | 0 | -3.59915E-01 | -4.39085E-01 | 1.88564E+00 | -7.83224E+00 | 1.63691E+01 | -1.39927E+01 | 3.99334E+00 |
| 8 | 0 | -2.13554E-01 | 5.07277E-01 | -2.11887E+00 | 2.76632E+00 | -5.19544E-01 | -1.0338E+00 | 4.90923E-01 |
| 9 | 0 | -4.52048E-02 | 1.51194E+00 | -5.57055E+00 | 8.74391E+00 | -6.55745E+00 | 2.18277E+00 | -2.0009E-01 |
| 10 | -1 | 3.64445E-01 | -1.05724E+00 | 1.83472E+00 | -1.88816E+00 | 1.14633E+00 | -3.45145E-01 | 4.118E-02 |
| 11 | 0 | 5.94928E-01 | -1.70827E+00 | 2.07367E+00 | -1.04015E+00 | -6.33299E-01 | 1.34852E+00 | -9.22652E-01 |
| 12 | -1 | 5.18526E-01 | -1.81221E+00 | 2.73183E+00 | -2.59519E+00 | 1.61912E+00 | -6.60214E-01 | 1.69072E-01 |
| 13 | -1 | -5.93494E-01 | -2.54816E-01 | 8.81176E-01 | -7.33021E-01 | 3.27849E-01 | -8.82522E-02 | 1.43255E-02 |
| 14 | -1 | -1.03243E+00 | 9.35381E-01 | -6.39242E-01 | 3.29479E-01 | -1.20446E-01 | 2.93661E-02 | -4.48247E-03 |

| surface | A18 | A20 |
|---|---|---|
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 3.08356E-01 | -4.18203E-02 |
| 12 | -2.45783E-02 | 1.53972E-03 |
| 13 | -1.29522E-03 | 5.01917E-05 |
| 14 | 3.85358E-04 | -1.42048E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.613 | mm | 0.0105 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, number of
  surfaces, which surfaces belong to an element.
