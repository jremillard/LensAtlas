# Zoom lens, 11 elements, 2.57 to 63.23 mm, f/1.85 to 3.5

- lens: US9291803B2/table-1
- source: US9291803B2
- example: TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.57 to 63.23
- f_number: 1.85 to 3.5
- half_field_deg: 19.11 to 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 4 aspheric surfaces. The focal length is 2.57 to 63.23
mm at f/1.85 to 3.5, with a half field of 19.11 to 1.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.57 | 1.85 | 19.11 | 0.72 | 23.21 | 8.64 | 2.8 | 3.84 |
| 2 | 12.72 | 2.84 | 5.015 | 13.85 | 10.08 | 1.45 | 5.5 | 8.33 |
| 3 | 63.23 | 3.5 | 1.02 | 22.6 | 1.33 | 1.45 | 9.2 | 4.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.780 | 1 | 1.85478 / 24.8 | element 1 |
| 2 | 21.684 | 3.88 | 1.59522 / 67.7 | element 2 |
| 3 | -673.059 | 0.13 | air |  |
| 4 | 23.115 | 2.3 | 1.88300 / 40.8 | element 3 |
| 5 | 79.559 | d5 | air |  |
| 6 | 596.811 | 0.45 | 2.00100 / 29.1 | element 4 |
| 7 | 4.641 | 2.92 | air |  |
| 8 | -9.580 | 0.6 | 1.85135 / 40.1 | element 5, asphere |
| 9 | -876.262 | 0.24 | air | asphere |
| 10 | 109.709 | 1.65 | 1.95906 / 17.5 | element 6 |
| 11 | -12.462 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 11.067 | 1.88 | 1.76802 / 49.2 | element 7, asphere |
| 14 | -551.571 | 0.14 | air | asphere |
| 15 | 9.804 | 3.78 | 1.43875 / 94.9 | element 8 |
| 16 | -9.740 | 0.13 | air |  |
| 17 | 23.507 | 0.42 | 2.00100 / 29.1 | element 9 |
| 18 | 5.410 | d18 | air |  |
| 19 | 9.177 | 3.66 | 1.48749 / 70.2 | element 10 |
| 20 | -13.006 | 0.42 | 2.00069 / 25.5 | element 11 |
| 21 | -19.696 | d21 | air |  |
| 22 | infinity | 1.78 | 1.51633 / 64.1 | prism, filter or cover glass |
| 23 | infinity | 1.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -8.17469 | -9.69765E-04 | 6.3974E-06 | -1.97567E-06 | 0 | 0 |
| 9 | 46424.1 | -2.70529E-04 | -3.02651E-05 | -1.02953E-07 | 0 | 0 |
| 13 | -1.08675 | 5.93204E-05 | -6.20605E-06 | 2.62107E-07 | -3.38035E-08 | 7.22418E-10 |
| 14 | -65748.1 | 3.22971E-04 | 1.14963E-06 | 3.75177E-09 | -2.56536E-08 | 8.07604E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.57 | mm | 0.0103 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.34 | mm | 0.0124 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.72 | mm | 0.0509 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.34 | mm | 0.0215 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 63.23 | mm | 0.253 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.34 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
