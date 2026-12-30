# Zoom lens, 12 elements, 3.4 to 32.68 mm, f/1.85 to 1.93

- lens: US7692862B2/table-9
- source: US7692862B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4 to 32.68
- f_number: 1.85 to 1.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens capable of image stabilization and
imaging apparatus". It has 12 elements and 4 aspheric surfaces. The focal length is 3.4 to 32.68 mm
at f/1.85 to 1.93. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d17 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 3.4 | 1.85 | 0.75 | 17.41 | 4.87 | 3.05 | 0.99972 |
| 2 | 10.55 | 2.06 | 10.11 | 8.05 | 2.85 | 5.07 | 1.00003 |
| 3 | 32.68 | 1.93 | 15.91 | 2.25 | 3.96 | 3.96 | 0.99485 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.676 | 1.15 | 1.84660 / 23.9 | element 1 |
| 2 | 22.785 | 5.2 | 1.62041 / 60.3 | element 2 |
| 3 | -126.687 | 0.1 | air |  |
| 4 | 20.215 | 3.39 | 1.77250 / 49.6 | element 3 |
| 5 | 62.146 | d5 | air |  |
| 6 | 150.196 | 0.62 | 1.88299 / 40.7 | element 4 |
| 7 | 6.084 | 2.69 | air |  |
| 8 | -10.759 | 0.61 | 1.71299 / 53.8 | element 5 |
| 9 | 6.925 | 2.42 | 1.84660 / 23.9 | element 6 |
| 10 | -161.925 | d10 | air |  |
| 11 | infinity | 1.18 | air | stop |
| 12 | 89.164 | 1.39 | 1.80517 / 25.4 | element 7 |
| 13 | -40.898 | 1.18 | air |  |
| 14 | -19.241 | 1.1 | 1.80348 / 40.4 | element 8, asphere |
| 15 | -206.845 | 1.33 | air |  |
| 16 | 11.588 | 1.65 | 1.51007 / 56.2 | element 9, asphere |
| 17 | 24.137 | d17 | air |  |
| 18 | 20.754 | 2.53 | 1.48749 / 70.4 | element 10 |
| 19 | -13.156 | 0.64 | 1.84660 / 23.9 | element 11 |
| 20 | -114.106 | 0.1 | air |  |
| 21 | 19.110 | 3.19 | 1.51564 / 62.7 | element 12, asphere |
| 22 | -9.217 | d22 | air | asphere |
| 23 | infinity | 14.95 | 1.51680 / 64.2 | prism, filter or cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | -5.69787 | -2.02379E-04 | 8.97051E-05 | -5.10968E-05 | -2.96881E-06 | 2.875E-06 | 1.87947E-07 | -1.79586E-07 | 1.82815E-08 | 0 | 0 |
| 16 | -0.97542 | 0 | -4.26309E-05 | 0 | 1.77999E-06 | 0 | -2.52921E-07 | 0 | 6.30167E-09 | 0 | 0 |
| 21 | -13.31234 | 1.05377E-04 | -1.52853E-04 | -1.95178E-05 | -5.05535E-09 | 1.74791E-07 | -2.69979E-08 | -2.13306E-08 | -5.63042E-09 | -7.41125E-10 | 8.0555E-11 |
| 22 | -0.29868 | 9.61152E-05 | -9.74627E-06 | 4.7924E-06 | -6.43473E-07 | -3.32578E-07 | -5.91915E-08 | -6.17879E-09 | -5.17864E-10 | -1.80691E-10 | -1.03807E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.0136 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 10.55 | mm | 0.0422 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 32.68 | mm | 0.131 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table prints 0.75 for the last distance. The rays do not meet there at every position, so the
  paraxial focus is used here. The printed distance may be one of a cover glass, of one position
  only or of another focus setting.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
