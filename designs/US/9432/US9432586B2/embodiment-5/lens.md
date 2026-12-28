# Zoom lens, 8 elements, 14.489 to 40.534 mm, f/3.64 to 5.83

- lens: US9432586B2/embodiment-5
- source: US9432586B2
- example: Embodiment 5, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.489 to 40.534
- f_number: 3.64 to 5.83
- half_field_deg: 39.93 to 14.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 8 elements and 6 aspheric
surfaces. The focal length is 14.489 to 40.534 mm at f/3.64 to 5.83, with a half field of 39.93 to
14.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4894 | 3.64009 | 39.9267 | 22.6387 | 1.7859 | 7.848 | 14.228572 |
| 2 | 24.2345 | 5.2003 | 24.1215 | 8.9507 | 4.6434 | 12.6784 | 14.211902 |
| 3 | 40.5342 | 5.82531 | 14.637 | 0.82 | 8.4459 | 20.9392 | 14.146358 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 215.3095 | 0.8 | 1.72916 / 54.7 | element 1 |
| 2 | 11.3245 | 4.7044 | air |  |
| 3 | 25.6346 | 1.9276 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 53.7232 | d4 | air | asphere |
| 5 | 14.1083 | 2.9552 | 1.80755 / 40.9 | element 3, asphere |
| 6 | -82.9365 | 1.0225 | air | asphere |
| 7 | infinity | 2.1283 | air | stop |
| 8 | -29.2957 | 0.5 | 1.8061 / 33.3 | element 4 |
| 9 | 9.1465 | 3.0542 | 1.5168 / 64.2 | element 5 |
| 10 | -14.0378 | 1 | air |  |
| 11 | 27.8163 | 1.5 | 1.834 / 37.3 | element 6 |
| 12 | 113.1336 | d12 | air |  |
| 13 | -82.7393 | 1 | 1.6355 / 23.9 | element 7, asphere |
| 14 | 16.0319 | d14 | air | asphere |
| 15 | 125.2844 | 2.9941 | 1.84666 / 23.8 | element 8 |
| 16 | -42.9846 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.703282 | -9.19536E-06 | 6.95522E-07 | -7.1125E-09 | 2.65621E-11 |
| 4 | 0 | -4.8715E-05 | 5.74271E-07 | -9.21956E-09 | 2.97866E-11 |
| 5 | 0 | -8.19097E-06 | -1.04169E-06 | 2.10158E-08 | -6.64784E-10 |
| 6 | 0 | 3.78892E-05 | -1.55547E-06 | 3.19629E-08 | -8.67234E-10 |
| 13 | 0 | 2.22548E-04 | -1.24649E-05 | 5.11837E-07 | -9.32953E-09 |
| 14 | 0 | 2.55244E-04 | -1.21377E-05 | 4.34042E-07 | -7.11501E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4894 | mm | 0.058 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.22872 | mm | 0.0569 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.9267 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 24.2345 | mm | 0.0969 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.21216 | mm | 0.0568 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 40.5342 | mm | 0.162 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.14689 | mm | 0.0566 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
