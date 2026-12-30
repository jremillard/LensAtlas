# Zoom lens, 13 elements, 3.41 to 32.69 mm, f/1.85 to 1.99

- lens: US7692862B2/table-3
- source: US7692862B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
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
imaging apparatus". It has 13 elements and 4 aspheric surfaces. The focal length is 3.41 to 32.69 mm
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

| position | focal length | F-number | d5 | d10 | d18 | d23 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 3.41 | 1.85 | 0.6 | 16.94 | 5.26 | 2.7 | 1.00161 |
| 2 | 10.56 | 2.06 | 9.67 | 7.87 | 2.95 | 5.01 | 0.99882 |
| 3 | 32.69 | 1.99 | 15.15 | 2.39 | 3.55 | 4.41 | 1.00116 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.461 | 1.15 | 1.84660 / 23.9 | element 1 |
| 2 | 22.487 | 5.23 | 1.62299 / 58.1 | element 2 |
| 3 | -129.545 | 0.1 | air |  |
| 4 | 19.095 | 3.44 | 1.72915 / 54.7 | element 3 |
| 5 | 56.182 | d5 | air |  |
| 6 | 74.635 | 0.6 | 1.88299 / 40.7 | element 4 |
| 7 | 6.051 | 2.54 | air |  |
| 8 | -8.451 | 0.59 | 1.77250 / 49.6 | element 5 |
| 9 | 6.502 | 2.45 | 1.84660 / 23.9 | element 6 |
| 10 | -50.441 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 17.702 | 1.61 | 1.62004 / 36.3 | element 7 |
| 13 | -75.724 | 0.97 | air |  |
| 14 | -26.992 | 1.45 | 1.68258 / 31.3 | element 8, asphere |
| 15 | -14.578 | 0.58 | 1.83480 / 42.7 | element 9 |
| 16 | 459.108 | 0.7 | air |  |
| 17 | 8.697 | 1.19 | 1.51007 / 56.2 | element 10, asphere |
| 18 | 12.561 | d18 | air |  |
| 19 | -436.227 | 0.65 | 1.84660 / 23.9 | element 11 |
| 20 | 12.492 | 2.42 | 1.48749 / 70.4 | element 12 |
| 21 | -23.937 | 0.1 | air |  |
| 22 | 11.731 | 3.28 | 1.51537 / 61.2 | element 13, asphere |
| 23 | -11.181 | d23 | air | asphere |
| 24 | infinity | 14.95 | 1.51680 / 64.2 | prism, filter or cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 14 | -0.08559 | -1.80886E-04 | 1.7593E-04 | -3.69722E-05 | 8.94463E-07 | 2.58142E-07 | 2.23283E-08 | 1.04457E-09 | 3.97509E-11 |
| 17 | -0.41611 | 0 | -1.54382E-04 | 0 | -8.93857E-07 | 0 | -1.90435E-10 | 0 | -2.03563E-10 |
| 22 | -1.14922 | 3.95047E-04 | -3.52626E-04 | 3.1743E-05 | 1.19363E-06 | -3.48725E-07 | -5.41341E-08 | -2.22051E-09 | 2.47802E-10 |
| 23 | 0.90133 | 2.97045E-04 | 3.32542E-05 | 1.68202E-05 | 9.37331E-07 | 1.60475E-08 | -1.42537E-08 | -4.12792E-09 | -7.0532E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.41 | mm | 0.0136 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.56 | mm | 0.0422 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 32.69 | mm | 0.131 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table prints 0.6 for the last distance. The rays do not meet there at every position, so the
  paraxial focus is used here. The printed distance may be one of a cover glass, of one position
  only or of another focus setting.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
