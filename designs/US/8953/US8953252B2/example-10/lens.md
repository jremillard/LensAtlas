# Zoom lens, 8 elements, 4.35 to 22.64 mm, f/3.35 to 6.73

- lens: US8953252B2/example-10
- source: US8953252B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.35 to 22.64
- f_number: 3.35 to 6.73
- half_field_deg: 38.96 to 8.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 7 aspheric surfaces. The focal length is 4.35 to 22.64 mm at f/3.35 to
6.73, with a half field of 38.96 to 8.66 degrees. The table gives 5 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.35 | 3.35 | 38.96 | 0.2 | 10.14 | 3.15 | 4.27 |
| 2 | 12.8 | 5.47 | 14.985 | 5.39 | 4.31 | 12.56 | 3.3 |
| 3 | 41.75 | 6.58 | 4.695 | 14.48 | 0.2 | 17.03 | 3.3 |
| 4 | 7.23 | 4.52 | 26.565 | 0.68 | 6.53 | 8.71 | 3.3 |
| 5 | 22.64 | 6.73 | 8.66 | 9.04 | 2.39 | 17.62 | 3.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.807 | 0.7 | 1.63493 / 23.9 | element 1 |
| 2 | 12.136 | 0.1 | air |  |
| 3 | 11.271 | 3.09 | 1.53071 / 55.69 | element 2 |
| 4 | -54.902 | d4 | air | asphere |
| 5 | -55.233 | 0.31 | 1.883 / 40.76 | element 3 |
| 6 | 4.839 | 1.79 | air |  |
| 7 | -66.497 | 0.6 | 1.53071 / 55.69 | element 4, asphere |
| 8 | 5.281 | 0.1 | air |  |
| 9 | 5.539 | 1.94 | 1.63493 / 23.9 | element 5 |
| 10 | -481687.59 | d10 | air | asphere |
| 11 | infinity | 0.2 | air | stop |
| 12 | 3.622 | 2.12 | 1.497 / 81.54 | element 6, asphere |
| 13 | -13.066 | 0.6 | air | asphere |
| 14 | 16.552 | 0.96 | 1.63493 / 23.9 | element 7 |
| 15 | 4.7 | d15 | air | asphere |
| 16 | infinity | 1.7 | 1.53071 / 55.69 | element 8 |
| 17 | -10.508 | d17 | air | asphere |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.4 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.90378E-05 | -1.82067E-08 | 3.61899E-10 | 0 |
| 7 | 0 | 4.29995E-04 | 7.48907E-06 | -2.97045E-07 | 6.27937E-08 |
| 10 | 0 | -2.67417E-04 | -1.50495E-05 | -2.18746E-07 | 0 |
| 12 | 0 | -1.16806E-03 | -1.40856E-04 | 1.17499E-05 | -1.39266E-06 |
| 13 | 0 | 8.6895E-04 | -6.6482E-05 | 1.13168E-05 | 0 |
| 15 | 0 | 3.48056E-03 | 4.51107E-04 | -1.4451E-05 | 1.00163E-05 |
| 17 | 0 | 3.607E-04 | -2.4088E-05 | 7.462E-07 | -1.023E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.35 | mm | 0.0174 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 12.8 | mm | 0.0512 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 41.75 | mm | 0.167 | printed | TABLE-US-00010 or the text next to it |
| f_4 | focal length | position 4 | 7.23 | mm | 0.0289 | printed | TABLE-US-00010 or the text next to it |
| f_5 | focal length | position 5 | 22.64 | mm | 0.0906 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
