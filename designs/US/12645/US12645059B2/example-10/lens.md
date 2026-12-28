# Zoom lens, 14 elements, 16.496 to 34.064 mm, f/4.12

- lens: US12645059B2/example-10
- source: US12645059B2
- example: Example 10, TABLE-US-00028 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.496 to 34.064
- f_number: 4.12
- half_field_deg: 56.2 to 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 14 elements and 7 aspheric surfaces. The focal length is 16.496 to 34.064
mm at f/4.12, with a half field of 56.2 to 33.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d17 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.496 | 4.12 | 56.2 | 17.546 | 2.095 | 3.833 | 0.598 | 15.777 |
| 2 | 24.562 | 4.12 | 42.9 | 6.471 | 1.002 | 3.9 | 0.734 | 27.771 |
| 3 | 34.064 | 4.12 | 33.1 | 0.125 | 0.11 | 4.581 | 0.801 | 41.357 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.87325 | 1.875 | 1.8167 / 46.33 | element 1 |
| 2 | 17.34958 | 3.761 | air |  |
| 3 | 22.01255 | 1.754 | 1.76346 / 51.65 | element 2, asphere |
| 4 | 12.55093 | 10.395 | air | asphere |
| 5 | -34.99436 | 1.5 | 1.52363 / 76.36 | element 3 |
| 6 | 61.87848 | 0.208 | air |  |
| 7 | 41.98346 | 4.428 | 1.90366 / 31.34 | element 4 |
| 8 | -83.91029 | d8 | air |  |
| 9 | 24.28927 | 1.969 | 1.93715 / 26.32 | element 5 |
| 10 | 13.69615 | 2.933 | 1.70894 / 43.54 | element 6 |
| 11 | 47.37166 | 3.526 | air | asphere |
| 12 | infinity | 1.503 | air | stop |
| 13 | 37.8075 | 0.376 | 1.88846 / 38.4 | element 7 |
| 14 | 14.92833 | 6.33 | 1.497 / 81.54 | element 8 |
| 15 | -28.49195 | 0.993 | air |  |
| 16 | 61.4656 | 6.169 | 1.51633 / 64.06 | element 9, asphere |
| 17 | -14.9984 | d17 | air | asphere |
| 18 | 74.99379 | 2.814 | 1.92286 / 18.9 | element 10 |
| 19 | -44.55694 | 1.034 | 1.8219 / 36.75 | element 11 |
| 20 | 16.966 | d20 | air |  |
| 21 | 60.70717 | 7.882 | 1.59522 / 67.73 | element 12 |
| 22 | -16.52949 | 0.8 | 1.91693 / 33.82 | element 13 |
| 23 | 69.99328 | d23 | air |  |
| 24 | -1657.91238 | 4.92 | 1.55332 / 71.68 | element 14, asphere |
| 25 | -38.16818 | d25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.1781993E-05 | -1.109854E-07 | 4.2077557E-10 | -7.0618851E-13 | -2.3675539E-16 |
| 4 | -0.422185 | 5.8385921E-06 | -1.4230839E-07 | -2.8797201E-10 | 4.0260157E-12 | -2.1429734E-14 |
| 11 | 0 | 3.9556716E-05 | 1.2858286E-07 | 1.6376326E-09 | -2.1640449E-11 | 2.3220899E-13 |
| 16 | 0 | -2.3339041E-05 | 2.0440868E-08 | 1.3738981E-10 | -1.1144346E-12 | 9.7344375E-15 |
| 17 | 0 | 4.1227061E-05 | -1.5204465E-07 | 7.7646911E-10 | -2.3987275E-12 | 1.7257107E-15 |
| 24 | 0 | 7.3723028E-05 | -2.7845468E-07 | 1.0282549E-09 | -3.0005939E-12 | 4.0419982E-15 |
| 25 | 0 | 3.496979E-05 | -5.175602E-08 | -1.116048E-10 | 1.8378605E-12 | -5.0772592E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.496 | mm | 0.066 | printed | TABLE-US-00028 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.777 | mm | 0.0631 | printed | TABLE-US-00028 or the text next to it |
| f_2 | focal length | position 2 | 24.562 | mm | 0.0982 | printed | TABLE-US-00028 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.771 | mm | 0.111 | printed | TABLE-US-00028 or the text next to it |
| f_3 | focal length | position 3 | 34.064 | mm | 0.136 | printed | TABLE-US-00028 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.357 | mm | 0.165 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
