# Zoom lens, 10 elements, 5.13 to 24.2 mm, f/3.51 to 6

- lens: US7746562B2/table-1
- source: US7746562B2
- example: TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 24.2
- f_number: 3.51 to 6
- half_field_deg: 41.35 to 8.855
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 8 aspheric surfaces. The focal length is 5.13 to 24.2 mm at f/3.51 to
6, with a half field of 41.35 to 8.855 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.51 | 41.35 | 0.6 | 9.64 | 13.07 | 2.7 | 4.2 |
| 2 | 11.03 | 4.88 | 18.995 | 5.4 | 4.84 | 7.09 | 10.28 | 2.6 |
| 3 | 24.2 | 6 | 8.855 | 9.74 | 0.5 | 1.05 | 16.33 | 2.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -159.447 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 12.734 | 1.85 | air |  |
| 3 | infinity | 9.15 | 1.90366 / 31.32 | prism, filter or cover glass |
| 4 | infinity | 0.2 | air |  |
| 5 | 21.062 | 2.8 | 1.76802 / 49.24 | element 2, asphere |
| 6 | -14.867 | d6 | air | asphere |
| 7 | -16.426 | 0.69 | 1.83481 / 42.71 | element 3, asphere |
| 8 | 11.811 | 0.44 | air | asphere |
| 9 | 27.619 | 1.4 | 1.92286 / 20.88 | element 4 |
| 10 | -25.129 | 0.7 | 1.88300 / 40.76 | element 5 |
| 11 | 39.277 | d11 | air |  |
| 12 | 7.705 | 1.04 | 1.59551 / 39.24 | element 6, asphere |
| 13 | 13.397 | 0.66 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 8.505 | 2.95 | 1.49700 / 81.54 | element 7, asphere |
| 16 | -17.023 | 0.15 | air | asphere |
| 17 | 9.405 | 3.13 | 1.75700 / 47.82 | element 8 |
| 18 | -24.712 | 0.64 | 2.00330 / 28.27 | element 9 |
| 19 | 5.684 | d19 | air |  |
| 20 | 9.391 | 2.3 | 1.52249 / 59.84 | element 10 |
| 21 | 38.786 | d21 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 | prism, filter or cover glass |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 | prism, filter or cover glass |
| 25 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.18078E-05 | -1.90391E-06 | 8.99387E-08 | -1.762E-09 |
| 6 | 0 | 7.65238E-05 | -1.74543E-06 | 8.30719E-08 | -1.62841E-09 |
| 7 | 0 | 2.78488E-04 | -1.18575E-05 | 3.97423E-07 | -6.09139E-09 |
| 8 | 0 | 1.31584E-05 | -9.91138E-06 | 1.93868E-07 | 0 |
| 12 | 0 | 2.89672E-04 | 2.36998E-06 | 9.78844E-07 | 0 |
| 13 | 0 | 6.53762E-04 | 2.72922E-06 | 1.51791E-06 | 0 |
| 15 | 0 | -1.12708E-04 | 7.45314E-06 | -4.75456E-07 | 2.59125E-08 |
| 16 | 0 | 2.39159E-04 | 9.88823E-06 | -6.26792E-07 | 3.4565E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.35 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.03 | mm | 0.0441 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.00863 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.995 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 24.2 | mm | 0.0968 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.022 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.855 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
