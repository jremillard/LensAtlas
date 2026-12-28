# Zoom lens, 14 elements, 8.293 to 17.287 mm, f/2.91 to 4

- lens: US10338361B2/example-3
- source: US10338361B2
- example: Practical Example 3, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.293 to 17.287
- f_number: 2.91 to 4
- half_field_deg: 53.44 to 31.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging optical
system, imaging apparatus, and camera system". It has 14 elements and 6 aspheric surfaces. The focal
length is 8.293 to 17.287 mm at f/2.91 to 4, with a half field of 53.44 to 31.85 degrees. The table
gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d17 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 8.2926 | 2.91114 | 53.4394 | 27.1193 | 1 | 2.0072 | 16.518788 |
| 2 | 11.4941 | 3.66667 | 42.7527 | 13.5206 | 1.3035 | 2.4916 | 19.838203 |
| 3 | 17.2867 | 3.99781 | 31.8532 | 0.962 | 3.4953 | 2 | 24.713286 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.1405 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 19.8714 | 3.0958 | air |  |
| 3 | 14.2426 | 2 | 1.7834 / 48.4 | element 2, asphere |
| 4 | 8.5809 | 12.3075 | air | asphere |
| 5 | -55.0977 | 3.3996 | 1.53992 / 65.4 | element 3 |
| 6 | 23.2721 | 0.6004 | air |  |
| 7 | 23.2721 | 3.6494 | 1.78134 / 26.5 | element 4 |
| 8 | 169.4645 | d8 | air |  |
| 9 | -34.4761 | 3.8393 | 1.58575 / 59.5 | element 5, asphere |
| 10 | -16.4472 | 0.3 | air | asphere |
| 11 | infinity | 7.3924 | air | stop |
| 12 | -169.348 | 2.737 | 1.84664 / 25.5 | element 6 |
| 13 | -10.2006 | 0.5 | 2.001 / 29.1 | element 7 |
| 14 | 14.785 | 3.4391 | 1.65672 / 56.7 | element 8 |
| 15 | -22.8549 | 0.3 | air |  |
| 16 | 31.7977 | 7.9906 | 1.497 / 81.6 | element 9 |
| 17 | -15.2426 | d17 | air |  |
| 18 | 76.7862 | 3.06 | 1.94595 / 18 | element 10 |
| 19 | -20.5831 | 0.7 | 1.8457 / 32.5 | element 11 |
| 20 | 34.4568 | d20 | air |  |
| 21 | 29.3128 | 3.6845 | 1.487 / 70.4 | element 12, asphere |
| 22 | -17.8685 | 1 | air | asphere |
| 23 | -18.848 | 0.7 | 1.83338 / 29.4 | element 13 |
| 24 | 11.4198 | 3.4872 | 1.57884 / 62.7 | element 14 |
| 25 | -175.0902 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.09991 | 4.72872E-05 | -9.32205E-07 | 7.99627E-09 | -3.01266E-11 | 4.27081E-14 |
| 4 | -0.587632 | 3.18731E-05 | -2.19619E-06 | 1.92127E-08 | -7.25028E-11 | -3.66905E-25 |
| 9 | 9.55981 | -8.28244E-05 | 6.86734E-07 | -1.19701E-08 | 2.3327E-10 | 1.17058E-30 |
| 10 | 0.468714 | -1.61378E-05 | 3.87331E-07 | -3.60392E-09 | 8.92024E-11 | 1.50418E-27 |
| 21 | 1.73261 | 2.05696E-05 | -2.28506E-07 | 4.59923E-09 | -2.7725E-11 | -2.77381E-24 |
| 22 | -0.147623 | 8.00543E-05 | -6.07163E-07 | 6.05844E-09 | -3.82506E-11 | -3.53748E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.2926 | mm | 0.0332 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.52014 | mm | 0.0661 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.4394 deg, position 1 | 10 | mm | 0.2 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 11.4941 | mm | 0.046 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.83997 | mm | 0.0794 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 17.2867 | mm | 0.0691 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.71575 | mm | 0.0989 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
