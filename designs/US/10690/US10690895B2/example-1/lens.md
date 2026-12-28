# Zoom lens, 15 elements, 12.372 to 98.005 mm, f/4.06 to 4.07

- lens: US10690895B2/example-1
- source: US10690895B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.372 to 98.005
- f_number: 4.06 to 4.07
- half_field_deg: 45.3 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 15 elements and 8 aspheric surfaces. The focal length is 12.372 to 98.005 mm at f/4.06
to 4.07, with a half field of 45.3 to 6.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.372 | 4.061 | 45.3 | 0.5 | 19.8 | 2 | 4.426 | 18.362 |
| 2 | 35.588 | 4.074 | 16.25 | 19.263 | 5.761 | 16.819 | 8.505 | 16.649 |
| 3 | 98.005 | 4.072 | 6.1 | 43.611 | 1 | 17.988 | 24.183 | 15.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.33 | 1.7 | 1.85478 / 24.8 | element 1 |
| 2 | 57.192 | 6.236 | 1.497 / 81.61 | element 2 |
| 3 | -2638.825 | 0.15 | air |  |
| 4 | 55.676 | 4.801 | 1.497 / 81.61 | element 3 |
| 5 | 280.127 | d5 | air |  |
| 6 | -214.906 | 1.8 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 12.623 | 6.7 | air | asphere |
| 8 | -26.244 | 1.2 | 1.497 / 81.61 | element 5 |
| 9 | 62.822 | 2.813 | 1.85478 / 24.8 | element 6 |
| 10 | -27.095 | 1.448 | air |  |
| 11 | -15.473 | 1.2 | 1.7432 / 49.34 | element 7, asphere |
| 12 | -55.735 | d12 | air | asphere |
| 13 | infinity | 1.5 | air | stop |
| 14 | 16.974 | 5.852 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -76.148 | 1.136 | air | asphere |
| 16 | -475.191 | 2.3 | 1.6393 / 44.87 | element 9 |
| 17 | -32.066 | 0.3 | air |  |
| 18 | 132.65 | 1 | 1.90366 / 31.32 | element 10 |
| 19 | 13.751 | 5.825 | 1.497 / 81.61 | element 11 |
| 20 | -27.166 | d20 | air | asphere |
| 21 | 125.473 | 1.869 | 1.80518 / 25.42 | element 12 |
| 22 | -117.052 | 1 | 1.58313 / 59.38 | element 13 |
| 23 | 22.259 | d23 | air | asphere |
| 24 | 127.365 | 6.51 | 1.497 / 81.61 | element 14 |
| 25 | -19.078 | 1.3 | 1.85478 / 24.8 | element 15 |
| 26 | -26.03 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.5684E-05 | -7.3312E-08 | 0 | 0 |
| 7 | 0 | 2.3193E-05 | 3.9017E-07 | -9.5112E-10 | 5.4619E-11 |
| 11 | 0 | 4.3153E-05 | 2.521E-07 | -8.9826E-10 | -3.489E-12 |
| 12 | 0 | 1.2446E-05 | 4.8207E-08 | -1.2565E-09 | 0 |
| 14 | 0 | -3.1521E-05 | 4.0187E-08 | -5.9613E-10 | 7.2686E-13 |
| 15 | 0 | 5.3E-05 | -8.269E-08 | 2.4317E-11 | 0 |
| 20 | 0 | -6.9843E-06 | 5.9426E-08 | 0 | 0 |
| 23 | 0 | 6.3774E-06 | -3.564E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.372 | mm | 0.0495 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.362 | mm | 0.0734 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35.588 | mm | 0.142 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.649 | mm | 0.0666 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 98.005 | mm | 0.392 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.68 | mm | 0.0627 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
