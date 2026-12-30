# Zoom lens, 11 elements, 2.57 to 63.23 mm, f/1.85 to 3.5

- lens: US9291803B2/table-2
- source: US9291803B2
- example: TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.57 to 63.23
- f_number: 1.85 to 3.5
- half_field_deg: 18.81 to 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 3 aspheric surfaces. The focal length is 2.57 to 63.23
mm at f/1.85 to 3.5, with a half field of 18.81 to 1.02 degrees. The table gives 3 positions.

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
| 1 | 2.57 | 1.85 | 18.81 | 0.72 | 24.3 | 11.06 | 4.27 | 4.45 |
| 2 | 12.89 | 2.84 | 4.95 | 14.5 | 10.52 | 1.7 | 8.41 | 9.67 |
| 3 | 63.23 | 3.5 | 1.02 | 23.69 | 1.33 | 2.35 | 10.61 | 6.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.949 | 1.1 | 1.85478 / 24.8 | element 1 |
| 2 | 23.385 | 4.01 | 1.59522 / 67.7 | element 2 |
| 3 | -309.884 | 0.13 | air |  |
| 4 | 24.302 | 2.34 | 1.88300 / 40.8 | element 3 |
| 5 | 85.758 | d5 | air |  |
| 6 | 843.739 | 0.45 | 2.00100 / 29.1 | element 4 |
| 7 | 5.509 | 2.8 | air |  |
| 8 | -9.280 | 0.6 | 1.85135 / 40.1 | element 5 |
| 9 | 35.265 | 0.32 | air | asphere |
| 10 | 27.948 | 1.79 | 1.95906 / 17.5 | element 6 |
| 11 | -15.904 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 14.883 | 1.79 | 1.69350 / 53.2 | element 7, asphere |
| 14 | -7872.868 | 1.7 | air | asphere |
| 15 | 17.400 | 3.73 | 1.43875 / 94.9 | element 8 |
| 16 | -12.100 | 0.12 | air |  |
| 17 | 18.586 | 0.6 | 2.00100 / 29.1 | element 9 |
| 18 | 8.307 | d18 | air |  |
| 19 | 11.724 | 5.05 | 1.49700 / 81.5 | element 10 |
| 20 | -10.828 | 0.6 | 1.85478 / 24.8 | element 11 |
| 21 | -19.206 | d21 | air |  |
| 22 | infinity | 1.78 | 1.51633 / 64.1 | prism, filter or cover glass |
| 23 | infinity | 1.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 15.2152 | -2.63889E-04 | 2.74803E-06 | 5.16564E-08 | -4.81128E-09 |
| 13 | 1.07717 | 3.01455E-05 | -1.12904E-06 | -1.899E-08 | 0 |
| 14 | -9.21904E+07 | 3.04795E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.57 | mm | 0.0103 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.33 | mm | 0.0122 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12.89 | mm | 0.0516 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.33 | mm | 0.0222 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 63.23 | mm | 0.253 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.33 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
