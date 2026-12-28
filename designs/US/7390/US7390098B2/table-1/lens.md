# Wide-angle lens, 13 elements, 9.851 mm, f/2

- lens: US7390098B2/table-1
- source: US7390098B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.851
- f_number: 2
- half_field_deg: 45.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens, and
projection display apparatus and rear projection display apparatus using the projection lens". It
has 13 elements and 2 aspheric surfaces. The focal length is 9.851 mm at f/2, with a half field of
45.4 degrees.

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
- Half field: 45.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.134 | 3.8 | 1.49015 / 57.2 | element 1, asphere |
| 2 | 39.178 | 22.566 | air | asphere |
| 3 | -145.947 | 2 | 1.58913 / 61.3 | element 2 |
| 4 | 31.636 | 98 | air |  |
| 5 | 132.437 | 3.3 | 1.80609 / 33.3 | element 3 |
| 6 | -716.525 | 1.8 | air |  |
| 7 | -49.478 | 1.5 | 1.6968 / 55.5 | element 4 |
| 8 | 34.302 | 5 | 1.64769 / 33.8 | element 5 |
| 9 | -133.727 | 0.3 | air |  |
| 10 | 47.032 | 3.5 | 1.64769 / 33.8 | element 6 |
| 11 | 174.892 | 10 | air |  |
| 12 | infinity | 14.704 | air | stop |
| 13 | 105.245 | 1.5 | 1.80609 / 33.3 | element 7 |
| 14 | 46.491 | 2 | air |  |
| 15 | 931.813 | 4 | 1.5168 / 64.2 | element 8 |
| 16 | -71.322 | 0.3 | air |  |
| 17 | 54.736 | 7.5 | 1.497 / 81.6 | element 9 |
| 18 | -33.119 | 1.5 | 1.80609 / 33.3 | element 10 |
| 19 | 70.96 | 1.2 | air |  |
| 20 | 88.324 | 4.3 | 1.497 / 81.6 | element 11 |
| 21 | -73.673 | 0.3 | air |  |
| 22 | 68.948 | 7.7 | 1.497 / 81.6 | element 12 |
| 23 | -60.557 | 40 | air |  |
| 24 | 75.5 | 5 | 1.834 / 37.3 | element 13 |
| 25 | infinity | 16.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -138.5827 | 3.39809E-06 | -4.79187E-10 | -7.64881E-14 | 6.8021E-17 |
| 2 | -0.73495 | -3.42123E-06 | 6.95073E-09 | -6.21352E-12 | 1.43583E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.851 | mm | 0.0394 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
