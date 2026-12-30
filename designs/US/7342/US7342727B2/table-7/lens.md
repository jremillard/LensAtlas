# Zoom lens, 7 elements, 8.11 to 23.38 mm, f/2.84 to 5.24

- lens: US7342727B2/table-7
- source: US7342727B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.11 to 23.38
- f_number: 2.84 to 5.24
- half_field_deg: 30.07 to 10.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image capture apparatus". It has 7
elements and 6 aspheric surfaces. The focal length is 8.11 to 23.38 mm at f/2.84 to 5.24, with a
half field of 30.07 to 10.68 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 8.11 | 2.84 | 30.07 | 17.017 | 6.608 | 3.367 | 1.35367 |
| 2 | 13.78 | 3.74 | 17.96 | 7.201 | 13.158 | 2.597 | 1.31811 |
| 3 | 23.38 | 5.24 | 10.68 | 1.22 | 22.63 | 1.6 | 1.29251 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 354.049 | 1 | 1.78590 / 43.934 | element 1 |
| 2 | 33.114 | 1.25 | air |  |
| 3 | 39.660 | 1.12 | 1.80611 / 40.734 | element 2, asphere |
| 4 | 7.875 | 1.62 | air | asphere |
| 5 | 12.009 | 2.105 | 1.80518 / 25.456 | element 3 |
| 6 | 47.636 | d6 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | 6.629 | 1.904 | 1.69350 / 53.201 | element 4, asphere |
| 9 | -56.284 | 0.1 | air | asphere |
| 10 | 13.130 | 1.8 | 1.83500 / 42.984 | element 5 |
| 11 | -17.270 | 0.45 | 1.71736 / 29.501 | element 6 |
| 12 | 4.436 | d12 | air |  |
| 13 | 24.017 | 2 | 1.58313 / 59.461 | element 7, asphere |
| 14 | -24.458 | d14 | air | asphere |
| 15 | infinity | 0.44 | 1.44524 / 27.700 | prism, filter or cover glass |
| 16 | infinity | 0.9 | air |  |
| 17 | infinity | 0.5 | 1.56883 / 56.044 | prism, filter or cover glass |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.90135E-05 | -8.28844E-07 | 4.75428E-08 | -4.62761E-10 |
| 4 | 0 | -1.82056E-04 | -3.65764E-06 | 1.11552E-07 | -1.99236E-09 |
| 8 | 0 | -3.69117E-04 | -1.51621E-07 | -7.13651E-07 | 1.89645E-08 |
| 9 | 0 | 9.8586E-05 | 6.97875E-06 | -1.19062E-06 | 4.96804E-08 |
| 13 | 0 | 3.73094E-05 | -5.60406E-06 | 9.99786E-09 | 1.94835E-09 |
| 14 | 0 | 2.64375E-04 | -1.58033E-05 | 3.02607E-07 | -1.30693E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.11 | mm | 0.0324 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 13.78 | mm | 0.0551 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 23.38 | mm | 0.0935 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
