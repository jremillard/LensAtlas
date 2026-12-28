# Wide-angle lens, 13 elements, 9.674 mm, f/2.01

- lens: US7390098B2/table-9
- source: US7390098B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.674
- f_number: 2.01
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens, and
projection display apparatus and rear projection display apparatus using the projection lens". It
has 13 elements and 2 aspheric surfaces. The focal length is 9.674 mm at f/2.01, with a half field
of 46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.906 | 3.8 | 1.49015 / 57.2 | element 1, asphere |
| 2 | 29.766 | 23.277 | air | asphere |
| 3 | -147.847 | 2 | 1.58913 / 61.3 | element 2 |
| 4 | 27.081 | 77.284 | air |  |
| 5 | 82.032 | 3.6 | 1.80609 / 33.3 | element 3 |
| 6 | -616.766 | 1.8 | air |  |
| 7 | -53.084 | 1.5 | 1.6968 / 55.5 | element 4 |
| 8 | 35.819 | 5 | 1.64769 / 33.8 | element 5 |
| 9 | -103.75 | 0.3 | air |  |
| 10 | 33.752 | 3.5 | 1.62004 / 36.3 | element 6 |
| 11 | 51.33 | 5.5 | air |  |
| 12 | infinity | 13.728 | air | stop |
| 13 | 90.906 | 1.5 | 1.80609 / 33.3 | element 7 |
| 14 | 40.773 | 2 | air |  |
| 15 | 198.916 | 4 | 1.48749 / 70.4 | element 8 |
| 16 | -53.079 | 0.3 | air |  |
| 17 | 49.859 | 7.5 | 1.497 / 81.6 | element 9 |
| 18 | -26.986 | 1.5 | 1.80609 / 33.3 | element 10 |
| 19 | 62.53 | 1 | air |  |
| 20 | 81.403 | 4.8 | 1.48749 / 70.4 | element 11 |
| 21 | -90.228 | 0.3 | air |  |
| 22 | 64.245 | 7.7 | 1.497 / 81.6 | element 12 |
| 23 | -46.511 | 31 | air |  |
| 24 | 75.5 | 5 | 1.834 / 37.3 | element 13 |
| 25 | infinity | 15.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -41.15915 | 3.78951E-06 | -5.39148E-10 | -1.49128E-13 | 1.34374E-16 |
| 2 | -0.8196 | -4.49233E-06 | 8.10351E-09 | -7.8177E-12 | 1.64759E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.674 | mm | 0.0387 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
