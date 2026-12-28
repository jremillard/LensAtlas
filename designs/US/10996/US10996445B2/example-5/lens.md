# Camera lens, 12 elements, 35.114 mm, f/2.9

- lens: US10996445B2/example-5
- source: US10996445B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.114
- f_number: 2.9
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements and 4 aspheric surfaces. The focal length is 35.114 mm at f/2.9, with a half field of 40
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.83846 | 2.4 | 1.95906 / 17.47 | element 1 |
| 2 | 22.99612 | 6.08 | air |  |
| 3 | 90.08455 | 2.4 | 1.43875 / 94.66 | element 2 |
| 4 | 30.74659 | 2.5 | air |  |
| 5 | 33.43633 | 4.38 | 1.58313 / 59.42 | element 3, asphere |
| 6 | 38.88076 | 6.8 | air | asphere |
| 7 | 42.60904 | 3.75 | 2.00272 / 19.32 | element 4 |
| 8 | 350.14048 | 0.3 | air |  |
| 9 | 365.65836 | 3 | 2.00272 / 19.32 | element 5 |
| 10 | 431.91144 | 4.002 | air |  |
| 11 | -61.01515 | 3.18 | 1.59551 / 39.23 | element 6 |
| 12 | 35.84461 | 5.4 | 1.8707 / 40.73 | element 7 |
| 13 | -66.13986 | 4.74 | air |  |
| 14 | infinity | 9.3 | air | stop |
| 15 | -20.28161 | 2.4 | 1.71736 / 29.51 | element 8 |
| 16 | 45.25872 | 6.01 | 1.62041 / 60.37 | element 9 |
| 17 | -27.24681 | 0.3 | air |  |
| 18 | 58.91185 | 8.5 | 1.58313 / 59.42 | element 10, asphere |
| 19 | -30.14228 | 1.89 | air | asphere |
| 20 | -85.42229 | 3.03 | 1.673 / 38.15 | element 11 |
| 21 | 36.32136 | 8.91 | 1.55032 / 75.5 | element 12 |
| 22 | -569.05279 | 36.245 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 1.9176771E-05 | -6.41269E-07 | 6.6426287E-08 | 9.7482444E-10 | -9.0174929E-11 | -7.1980032E-12 | 2.1360896E-13 |
| 6 | 0 | 9.5061448E-06 | 9.714433E-07 | -7.7505364E-08 | 4.9366139E-09 | 2.3163374E-11 | -4.2509925E-12 | -1.5733689E-13 |
| 18 | 0 | 7.4013388E-07 | 2.8562456E-08 | -4.7473348E-09 | 4.2470415E-09 | -9.6280235E-11 | -6.619547E-12 | 7.3521817E-13 |
| 19 | 0 | 1.8422059E-05 | -1.5142404E-06 | 2.0738192E-07 | -9.3115008E-09 | -3.1743091E-10 | 6.1816706E-11 | -1.2066984E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 5 | 2.2501599E-14 | 1.2429492E-15 | 8.8546258E-17 | -2.2935403E-18 | -5.7278053E-19 | 1.7427104E-20 | -7.6724557E-22 |
| 6 | -3.3866563E-15 | 1.2189464E-15 | 6.6411963E-17 | 1.3330739E-17 | -8.3423563E-20 | 1.4036937E-21 | -1.3224077E-21 |
| 18 | -7.8600011E-15 | -5.4154482E-16 | -8.9095134E-18 | -5.3388062E-18 | 2.8984542E-19 | 4.7102141E-20 | -7.2423023E-22 |
| 19 | -7.2783819E-14 | 4.2167316E-15 | -3.2075539E-17 | 2.4954179E-18 | -1.5717942E-19 | -1.1918632E-20 | -5.5991643E-22 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 5 | -4.0595991E-23 | 2.1065506E-24 | 3.1320082E-25 |
| 6 | -3.0762347E-22 | -1.9649765E-23 | 2.7677757E-24 |
| 18 | -6.4423422E-23 | -8.1478897E-25 | 5.7657128E-26 |
| 19 | 3.5942709E-23 | -2.2072303E-24 | 5.1858805E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.114 | mm | 0.14 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 36.245 | mm | 0.145 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
