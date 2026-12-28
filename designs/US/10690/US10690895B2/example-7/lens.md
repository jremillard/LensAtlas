# Zoom lens, 17 elements, 12.238 to 78.455 mm, f/4.08

- lens: US10690895B2/example-7
- source: US10690895B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.238 to 78.455
- f_number: 4.08
- half_field_deg: 41.55 to 7.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 5 aspheric surfaces. The focal length is 12.238 to 78.455 mm at
f/4.08, with a half field of 41.55 to 7.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 12.238 | 4.08 | 41.55 | 0.6 | 35.599 | 2.886 | 4.455 |
| 2 | 30.963 | 4.08 | 18.85 | 14.507 | 12.43 | 9.471 | 13.593 |
| 3 | 78.455 | 4.079 | 7.55 | 39.496 | 1.2 | 17.007 | 14.108 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80 | 2.25 | 1.85478 / 24.8 | element 1 |
| 2 | 59.167 | 5.626 | 1.497 / 81.54 | element 2 |
| 3 | 546.31 | 0.15 | air |  |
| 4 | 51.514 | 4.59 | 1.497 / 81.54 | element 3 |
| 5 | 174.852 | d5 | air |  |
| 6 | -222.088 | 1.5 | 1.88202 / 37.22 | element 4, asphere |
| 7 | 15.586 | 8.174 | air | asphere |
| 8 | -20.946 | 1 | 1.618 / 63.4 | element 5 |
| 9 | 41.17 | 5.035 | 2.00069 / 25.46 | element 6 |
| 10 | -36.009 | 3.347 | air |  |
| 11 | -18.651 | 1 | 1.883 / 40.76 | element 7 |
| 12 | -29.364 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 20.1 | 4.452 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -87.433 | 2.452 | air | asphere |
| 16 | -179.947 | 3.465 | 1.497 / 81.54 | element 9 |
| 17 | -22.336 | 0.809 | air |  |
| 18 | 442.634 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 17.416 | 2.402 | 1.497 / 81.54 | element 11 |
| 20 | 31.167 | 1.3 | air |  |
| 21 | 23.658 | 1.1 | 1.95375 / 32.31 | element 12 |
| 22 | 13.218 | 5.897 | 1.72916 / 54.68 | element 13 |
| 23 | -59.692 | d23 | air |  |
| 24 | 417.171 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 11.189 | 3.042 | 1.8081 / 22.76 | element 15 |
| 26 | 18.964 | d26 | air |  |
| 27 | 65.196 | 9.352 | 1.497 / 81.54 | element 16, asphere |
| 28 | -16.001 | 1.3 | 1.90366 / 31.32 | element 17 |
| 29 | -20.29 | 15.122 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.1131E-06 | 5.6112E-08 | -2.297E-10 | 3.6374E-13 |
| 7 | 0 | -2.0193E-05 | 3.1058E-08 | 2.4791E-10 | -1.905E-12 |
| 14 | 0 | -1.2537E-06 | 6.4298E-08 | 5.3707E-11 | 7.1636E-13 |
| 15 | 0 | 5.6025E-05 | 8.3512E-08 | 3.2703E-10 | 0 |
| 27 | 0 | -1.261E-05 | 1.6806E-08 | 3.1468E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.238 | mm | 0.049 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.122 | mm | 0.0605 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 30.963 | mm | 0.124 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.122 | mm | 0.0605 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 78.455 | mm | 0.314 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.122 | mm | 0.0605 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
