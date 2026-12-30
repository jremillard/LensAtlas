# Zoom lens, 12 elements, 3.41 to 32.69 mm, f/1.85 to 1.99

- lens: US7692862B2/table-5
- source: US7692862B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.41 to 32.69
- f_number: 1.85 to 1.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens capable of image stabilization and
imaging apparatus". It has 12 elements and 4 aspheric surfaces. The focal length is 3.41 to 32.69 mm
at f/1.85 to 1.99. The table gives 3 positions.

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
| 1 | 3.41 | 1.85 | 0.7 | 17.75 | 5.21 | 3 | 0.99473 |
| 2 | 10.56 | 2.05 | 10.17 | 8.28 | 2.97 | 5.24 | 0.99423 |
| 3 | 32.69 | 1.99 | 15.96 | 2.49 | 3.49 | 4.71 | 0.99582 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.102 | 1.15 | 1.84660 / 23.9 | element 1 |
| 2 | 22.749 | 5.14 | 1.62041 / 60.3 | element 2 |
| 3 | -146.766 | 0.1 | air |  |
| 4 | 20.373 | 3.36 | 1.71299 / 53.8 | element 3 |
| 5 | 62.968 | d5 | air |  |
| 6 | infinity | 0.6 | 1.88299 / 40.7 | element 4 |
| 7 | 6.282 | 2.2 | air |  |
| 8 | -11.450 | 0.59 | 1.72915 / 54.7 | element 5 |
| 9 | 6.293 | 2.48 | 1.84660 / 23.9 | element 6 |
| 10 | 637.375 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 25.735 | 1.55 | 1.62004 / 36.2 | element 7 |
| 13 | -47.903 | 1.2 | air |  |
| 14 | -20.897 | 1.1 | 1.80348 / 40.4 | element 8, asphere |
| 15 | -1222.121 | 0.8 | air |  |
| 16 | 8.149 | 1.26 | 1.51007 / 56.2 | element 9, asphere |
| 17 | 12.824 | d17 | air |  |
| 18 | -150.223 | 0.63 | 1.84660 / 23.9 | element 10 |
| 19 | 14.503 | 1.99 | 1.48749 / 70.4 | element 11 |
| 20 | -138.706 | 0.1 | air |  |
| 21 | 10.473 | 3.54 | 1.51537 / 61.2 | element 12, asphere |
| 22 | -9.024 | d22 | air | asphere |
| 23 | infinity | 14.95 | 1.51680 / 64.2 | prism, filter or cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 14 | -0.13227 | -1.56356E-04 | 1.51065E-04 | -3.76654E-05 | 1.56106E-06 | 2.70651E-07 | 1.59144E-08 | 7.80958E-11 | -5.18904E-11 |
| 16 | -0.39632 | 0 | -1.53947E-04 | 0 | 4.25136E-07 | 0 | -7.08693E-08 | 0 | -7.58796E-10 |
| 21 | -2.06167 | 5.59352E-04 | -4.0905E-04 | 3.84915E-05 | 1.137E-06 | -4.67036E-07 | -7.46329E-08 | -4.27465E-09 | 6.60857E-11 |
| 22 | 0.41302 | 4.29467E-04 | 1.31854E-04 | 2.07753E-05 | 7.53172E-07 | -3.33037E-08 | -2.24279E-08 | -5.29518E-09 | -8.42938E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.41 | mm | 0.0136 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.56 | mm | 0.0422 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 32.69 | mm | 0.131 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table prints 0.7 for the last distance. The rays do not meet there at every position, so the
  paraxial focus is used here. The printed distance may be one of a cover glass, of one position
  only or of another focus setting.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
