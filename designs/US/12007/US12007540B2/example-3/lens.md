# Zoom lens, 17 elements, 72.16 to 291.506 mm, f/4.12 to 5.78

- lens: US12007540B2/example-3
- source: US12007540B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.16 to 291.506
- f_number: 4.12 to 5.78
- half_field_deg: 10.8 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements and 2 aspheric surfaces. The focal length is 72.16 to 291.506 mm at f/4.12 to 5.78, with a
half field of 10.8 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.16 | 4.12 | 10.8 | 2 | 16.662 | 15.339 | 2.345 | 3.932 |
| 2 | 127.955 | 4.98 | 6.2 | 26.468 | 7.543 | 8.629 | 9.055 | 15.801 |
| 3 | 291.506 | 5.78 | 2.8 | 68.605 | 1.871 | 16.096 | 1.588 | 33.218 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 205.96933 | 2 | 1.834 / 37.21 | element 1 |
| 2 | 95.90276 | 6.186 | 1.4139 / 100.82 | element 2 |
| 3 | -296.91414 | 0.15 | air |  |
| 4 | 84.46077 | 5.239 | 1.48749 / 70.44 | element 3 |
| 5 | 1465.72203 | d5 | air |  |
| 6 | 82.14405 | 1 | 1.72916 / 54.68 | element 4 |
| 7 | 41.51553 | 4.802 | 1.51633 / 64.14 | element 5 |
| 8 | -124.10702 | 3.141 | air |  |
| 9 | -434.49905 | 1.01 | 1.804 / 46.53 | element 6 |
| 10 | 17.30147 | 4.21 | 1.85896 / 22.73 | element 7 |
| 11 | 38.27414 | 5.521 | air |  |
| 12 | -32.13566 | 1 | 1.883 / 40.76 | element 8 |
| 13 | -362.93028 | d13 | air |  |
| 14 | 38.56554 | 4.867 | 1.58313 / 59.38 | element 9, asphere |
| 15 | -119.50546 | 0.15 | air | asphere |
| 16 | 43.94432 | 1 | 1.85896 / 22.73 | element 10 |
| 17 | 27.23918 | 7.01 | 1.497 / 81.54 | element 11 |
| 18 | -38.62218 | 2 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 30.18637 | 1 | 1.883 / 40.76 | element 12 |
| 21 | 18.57061 | 4.286 | 1.60738 / 56.82 | element 13 |
| 22 | 153.81266 | d22 | air |  |
| 23 | 66.8017 | 1 | 1.83481 / 42.74 | element 14 |
| 24 | 14.43231 | 2.038 | air |  |
| 25 | 164.75287 | 1.01 | 1.51633 / 64.14 | element 15 |
| 26 | 11.80971 | 2.847 | 1.6398 / 34.47 | element 16 |
| 27 | 50.56833 | d27 | air |  |
| 28 | -64.52682 | 2.765 | 1.58144 / 40.75 | element 17 |
| 29 | -31.51979 | 31.75 | air |  |
| 30 | infinity | 2.85 | 1.54763 / 54.99 |  |
| 31 | infinity | 1.145 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -9.6452955E-06 | 6.8850472E-07 | -3.1230718E-08 | -7.3584215E-09 | 5.7249775E-10 | 1.354122E-11 | -2.2228224E-12 |
| 15 | 0 | 3.8685591E-06 | 7.2484683E-07 | -5.489728E-08 | -4.1143453E-09 | 4.7730917E-10 | 4.0642451E-12 | -1.6974458E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.16 | mm | 0.289 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 127.955 | mm | 0.512 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 291.506 | mm | 1.17 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
