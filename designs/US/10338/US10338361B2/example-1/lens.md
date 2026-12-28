# Zoom lens, 15 elements, 8.268 to 17.243 mm, f/2.9 to 3.99

- lens: US10338361B2/example-1
- source: US10338361B2
- example: Practical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.268 to 17.243
- f_number: 2.9 to 3.99
- half_field_deg: 53.2 to 32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging optical
system, imaging apparatus, and camera system". It has 15 elements and 8 aspheric surfaces. The focal
length is 8.268 to 17.243 mm at f/2.9 to 3.99, with a half field of 53.2 to 32 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d16 | d19 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.2678 | 2.90468 | 53.1986 | 22.8204 | 1.3 | 6.8084 | 0.9372 | 14.1602 |
| 2 | 11.6445 | 3.56972 | 42.7157 | 10.6305 | 3.3512 | 4.7573 | 4.8164 | 14.155102 |
| 3 | 17.2434 | 3.98898 | 32.0045 | 1.5141 | 5.8971 | 2.2116 | 12.2095 | 14.145725 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.2871 | 1.5 | 1.8042 / 46.5 | element 1 |
| 2 | 16.1336 | 3.9388 | air |  |
| 3 | 20 | 2.2 | 1.58699 / 59.5 | element 2, asphere |
| 4 | 9.129 | 8.3675 | air | asphere |
| 5 | -54.566 | 1 | 1.55032 / 75.5 | element 3 |
| 6 | 16.1918 | 4.8 | 1.83481 / 42.7 | element 4 |
| 7 | 169.0148 | d7 | air |  |
| 8 | -23.061 | 2.85 | 1.58699 / 59.5 | element 5, asphere |
| 9 | -14.426 | 3.1066 | air | asphere |
| 10 | infinity | 1.6636 | air | stop |
| 11 | -486.4765 | 2.89 | 1.84666 / 23.8 | element 6 |
| 12 | -9.1389 | 1.2385 | 2.001 / 29.1 | element 7 |
| 13 | 15.3236 | 4.15 | 1.65412 / 39.7 | element 8 |
| 14 | -20.5805 | 0.3 | air |  |
| 15 | 32.451 | 4.1583 | 1.497 / 81.6 | element 9 |
| 16 | -14.577 | d16 | air |  |
| 17 | 459.5196 | 2.312 | 1.94595 / 18 | element 10 |
| 18 | -18.5608 | 0.5 | 1.84666 / 23.8 | element 11 |
| 19 | 22.9565 | d19 | air |  |
| 20 | 18.695 | 6.23 | 1.497 / 81.5 | element 12, asphere |
| 21 | -15.919 | 0.4995 | air | asphere |
| 22 | -23.7695 | 0.7 | 1.8061 / 33.3 | element 13 |
| 23 | 11.8685 | 2.91 | 1.62041 / 60.3 | element 14 |
| 24 | 27.7836 | d24 | air |  |
| 25 | 38.85 | 4.19 | 1.68893 / 31.1 | element 15, asphere |
| 26 | -82.334 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1.05646 | 1.80845E-05 | -8.08328E-07 | 7.06416E-09 | -2.77284E-11 | 4.27081E-14 | 0 |
| 4 | -0.525385 | -4.82252E-05 | -1.81753E-06 | 1.3993E-08 | -5.48449E-11 | -3.85433E-25 | 0 |
| 8 | 10 | -7.26578E-05 | 2.10308E-06 | 5.12892E-09 | 1.08723E-09 | 2.7356E-28 | 0 |
| 9 | 0.386971 | -2.38905E-05 | 9.02331E-07 | 3.54795E-09 | 2.42127E-10 | 1.36731E-27 | 0 |
| 20 | -0.00959638 | -1.07465E-05 | -9.96899E-08 | 2.16846E-09 | -3.81151E-11 | -2.77388E-24 | 0 |
| 21 | -0.344812 | 7.32993E-05 | -2.76039E-07 | 2.87734E-09 | -3.77924E-11 | -3.51797E-26 | 0 |
| 25 | -4.95556 | 3.50432E-05 | 1.14639E-07 | -7.59685E-10 | -4.78542E-12 | -2.89187E-25 | -1.27904E-27 |
| 26 | 9.46636 | 4.34406E-05 | 1.11655E-07 | -4.89866E-10 | -8.0605E-12 | 3.73554E-24 | -1.8099E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.2678 | mm | 0.0331 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.1608 | mm | 0.0566 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.1986 deg, position 1 | 10 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.6445 | mm | 0.0466 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.1558 | mm | 0.0566 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.2434 | mm | 0.069 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.1467 | mm | 0.0566 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
