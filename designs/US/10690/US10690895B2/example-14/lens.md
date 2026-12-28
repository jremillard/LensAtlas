# Zoom lens, 16 elements, 12.34 to 98.412 mm, f/4.08

- lens: US10690895B2/example-14
- source: US10690895B2
- example: Example 14, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.34 to 98.412
- f_number: 4.08
- half_field_deg: 42.6 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 16 elements and 6 aspheric surfaces. The focal length is 12.34 to 98.412 mm at f/4.08,
with a half field of 42.6 to 6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 12.34 | 4.078 | 42.6 | 0.503 | 55.517 | 1.864 | 20.122 |
| 2 | 34.991 | 4.08 | 17 | 15.348 | 11.892 | 10.536 | 11.45 |
| 3 | 98.412 | 4.083 | 6 | 52.984 | 1.708 | 14.506 | 7.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.558 | 2.2 | 1.85478 / 24.8 | element 1 |
| 2 | 60.691 | 6.423 | 1.497 / 81.54 | element 2 |
| 3 | 440.007 | 0.15 | air |  |
| 4 | 73.906 | 5.103 | 1.6516 / 58.55 | element 3 |
| 5 | 304.702 | d5 | air |  |
| 6 | 657.311 | 1.8 | 1.8061 / 40.92 | element 4, asphere |
| 7 | 15.035 | 9.898 | air | asphere |
| 8 | -30.07 | 1.2 | 1.497 / 81.54 | element 5 |
| 9 | 26.309 | 5.063 | 1.92119 / 23.96 | element 6 |
| 10 | -185.12 | 0.995 | air |  |
| 11 | -54.904 | 1.2 | 2.00069 / 25.46 | element 7 |
| 12 | -298.087 | d12 | air |  |
| 13 | infinity | 0.942 | air | stop |
| 14 | 24.194 | 3.775 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -77.521 | 1.308 | air | asphere |
| 16 | 183.306 | 1 | 1.883 / 40.76 | element 9 |
| 17 | 24.629 | 3.694 | 1.497 / 81.54 | element 10 |
| 18 | -54.78 | 1.177 | air |  |
| 19 | 40.868 | 1 | 2.001 / 29.13 | element 11 |
| 20 | 24.665 | 5.337 | 1.497 / 81.54 | element 12 |
| 21 | -19.586 | d21 | air | asphere |
| 22 | -186.897 | 2.495 | 1.75211 / 25.05 | element 13 |
| 23 | -14.655 | 1 | 1.7432 / 49.34 | element 14 |
| 24 | 14.081 | d24 | air | asphere |
| 25 | 30.309 | 7.34 | 1.497 / 81.54 | element 15 |
| 26 | -20.357 | 1.4 | 1.92286 / 20.88 | element 16 |
| 27 | -31.754 | 24.567 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -9.0113 | 1.019E-05 | -3.4485E-08 | 6.5676E-11 | -5.532E-14 |
| 7 | -0.2292 | 1.0226E-05 | 2.6993E-08 | -3.5447E-10 | 1.6036E-12 |
| 14 | 0 | 4.8386E-06 | 1.6207E-07 | 9.4568E-10 | 0 |
| 15 | 0 | 5.7409E-05 | 1.8471E-07 | 1.3158E-09 | 0 |
| 21 | 0 | 3.5256E-06 | 3.2055E-09 | 0 | 0 |
| 24 | 0.1042 | -3.2305E-05 | -1.0747E-07 | -1.6505E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.34 | mm | 0.0494 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 24.567 | mm | 0.0983 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 34.991 | mm | 0.14 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.567 | mm | 0.0983 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 98.412 | mm | 0.394 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.567 | mm | 0.0983 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
