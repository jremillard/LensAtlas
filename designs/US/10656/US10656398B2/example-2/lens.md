# Zoom lens, 17 elements, 12.238 to 97.981 mm, f/4.08 to 4.07

- lens: US10656398B2/example-2
- source: US10656398B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.238 to 97.981
- f_number: 4.08 to 4.07
- half_field_deg: 42.25 to 6.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 8 aspheric surfaces. The focal length is 12.238 to 97.981 mm at f/4.08
to 4.07, with a half field of 42.25 to 6.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.238 | 4.075 | 42.25 | 0.6 | 17.691 | 21 | 2.5 | 4.263 |
| 2 | 34.627 | 4.075 | 17.1 | 14.011 | 6.972 | 5.014 | 13.3 | 12.406 |
| 3 | 97.981 | 4.073 | 6.15 | 44.11 | 1 | 1.506 | 19.586 | 14.689 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.868 | 2.25 | 1.85478 / 24.8 | element 1 |
| 2 | 60.902 | 6 | 1.497 / 81.54 | element 2 |
| 3 | -1493.46 | 0.15 | air |  |
| 4 | 48.944 | 4.602 | 1.497 / 81.54 | element 3 |
| 5 | 134.439 | d5 | air |  |
| 6 | 174.592 | 1.5 | 1.883 / 40.76 | element 4 |
| 7 | 12.382 | 5.95 | air |  |
| 8 | -61.925 | 1.6 | 1.497 / 81.54 | element 5, asphere |
| 9 | 34.608 | 1.091 | air | asphere |
| 10 | 6000 | 5.664 | 1.85478 / 24.8 | element 6 |
| 11 | -20.382 | 0.997 | air |  |
| 12 | -15.46 | 1.2 | 1.8061 / 40.92 | element 7, asphere |
| 13 | -33.768 | d13 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 21.437 | 4.468 | 1.58313 / 59.38 | element 8, asphere |
| 16 | -302.665 | 3.401 | air | asphere |
| 17 | 35.824 | 3.367 | 1.497 / 81.54 | element 9 |
| 18 | -89.832 | 0.2 | air |  |
| 19 | 55.128 | 1 | 1.91082 / 35.25 | element 10 |
| 20 | 13.177 | 3.413 | 1.53996 / 59.46 | element 11 |
| 21 | 26.168 | 1.2 | air |  |
| 22 | 22.428 | 1.15 | 1.74077 / 27.79 | element 12 |
| 23 | 18.137 | 6.467 | 1.497 / 81.54 | element 13 |
| 24 | -40.53 | d24 | air | asphere |
| 25 | -409.537 | 0.9 | 1.8061 / 40.92 | element 14 |
| 26 | 13.247 | 2.996 | 1.8081 / 22.76 | element 15 |
| 27 | 25.765 | d27 | air |  |
| 28 | 49.615 | 9.34 | 1.59201 / 67.02 | element 16, asphere |
| 29 | -17.859 | 1.3 | 1.90366 / 31.32 | element 17 |
| 30 | -32.538 | 15.322 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.9753E-05 | -2.468E-07 | 3.005E-10 | 0 |
| 9 | 0 | -3.5396E-05 | -2.9197E-07 | 0 | 0 |
| 12 | 0 | 1.3572E-05 | 5.825E-08 | 0 | 0 |
| 13 | 0 | -1.2282E-05 | 0 | 0 | 0 |
| 15 | 0 | -8.8594E-06 | -8.6927E-09 | -4.782E-11 | -1.0166E-14 |
| 16 | 0 | 1.3582E-05 | -1.462E-08 | 0 | 0 |
| 24 | 0 | 1.7867E-05 | 1.1887E-08 | -4.8566E-11 | 0 |
| 28 | 0 | 2.4885E-06 | 2.0316E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.238 | mm | 0.049 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.322 | mm | 0.0613 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 34.627 | mm | 0.139 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.322 | mm | 0.0613 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 97.981 | mm | 0.392 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.322 | mm | 0.0613 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
