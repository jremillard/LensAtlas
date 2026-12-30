# Zoom lens, 10 elements, 4.43 to 61.89 mm, f/3.29 to 5.99

- lens: US8503100B2/table-5
- source: US8503100B2
- example: TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 61.89
- f_number: 3.29 to 5.99
- half_field_deg: 41.23 to 3.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 10 elements
and 4 aspheric surfaces. The focal length is 4.43 to 61.89 mm at f/3.29 to 5.99, with a half field
of 41.23 to 3.53 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 3.29 | 41.23 | 0.4 | 18.471 | 5.43 | 4.861 |
| 2 | 17.41 | 4.71 | 12.55 | 8.276 | 3.498 | 3.491 | 13.877 |
| 3 | 61.89 | 5.99 | 3.53 | 18.712 | 1.333 | 23.743 | 4.652 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.179 | 0.9 | 1.90366 / 31.32 | element 1 |
| 2 | 18.778 | 3.518 | 1.49700 / 81.61 | element 2 |
| 3 | 92.739 | 0.1 | air |  |
| 4 | 19.167 | 2.725 | 1.59282 / 68.63 | element 3 |
| 5 | 71.461 | d5 | air |  |
| 6 | 46.730 | 0.57 | 1.88300 / 40.81 | element 4 |
| 7 | 5.409 | 3.101 | air |  |
| 8 | -20.159 | 0.57 | 1.88300 / 40.81 | element 5 |
| 9 | 20.159 | 0.303 | air |  |
| 10 | 12.786 | 1.406 | 1.94595 / 17.98 | element 6 |
| 11 | 474.661 | d11 | air |  |
| 12 | infinity | 0.417 | air | stop |
| 13 | 6.636 | 2.43 | 1.58313 / 59.46 | element 7, asphere |
| 14 | -14.895 | 0.1 | air | asphere |
| 15 | 6.274 | 1.28 | 1.49700 / 81.61 | element 8 |
| 16 | -32.927 | 0.42 | 1.67270 / 32.17 | element 9 |
| 17 | 4.281 | d17 | air |  |
| 18 | 15.232 | 1.673 | 1.58313 / 59.46 | element 10, asphere |
| 19 | -92.982 | d19 | air | asphere |
| 20 | infinity | 0.8 | 1.51680 / 64.20 | prism, filter or cover glass |
| 21 | infinity | 0.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 1.3844 | -1.15854E-03 | -4.36641E-05 | -1.34805E-06 | -1.01686E-07 |
| 14 | 0 | -8.55484E-06 | -1.40015E-05 | -1.80618E-06 | 7.2019E-08 |
| 18 | 0 | 7.65238E-05 | -5.83692E-06 | 2.26681E-08 | 1.7255E-09 |
| 19 | 0 | 1.3337E-04 | -1.01203E-05 | 1.62454E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.81 | mm | 0.0216 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 17.41 | mm | 0.0696 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.81 | mm | 0.0228 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 61.89 | mm | 0.248 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.81 | mm | 0.0486 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
