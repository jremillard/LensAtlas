# Zoom lens, 13 elements, 12.25 to 58.496 mm, f/3.52 to 5.79

- lens: US8004585B2/embodiment-18
- source: US8004585B2
- example: Embodiment 18, TABLE-US-00070 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.25 to 58.496
- f_number: 3.52 to 5.79
- half_field_deg: 43.81 to 10.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 13 elements and 4 aspheric surfaces. The focal length is 12.25
to 58.496 mm at f/3.52 to 5.79, with a half field of 43.81 to 10.44 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d17 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.2497 | 3.52073 | 43.8136 | 0.8 | 15.75 | 2.3871 | 3.8361 | 14.251994 |
| 2 | 26.7697 | 4.69668 | 22.023 | 13.856 | 6.638 | 3.7055 | 1.7097 | 24.42028 |
| 3 | 58.4965 | 5.7891 | 10.4393 | 28.61 | 1.5347 | 4.0618 | 1.1283 | 35.648997 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.8449 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 36.5199 | 3.6476 | 1.62299 / 58.1 | element 2 |
| 3 | 79.0043 | 0.1 | air |  |
| 4 | 41.5211 | 3.7275 | 1.72916 / 54.7 | element 3 |
| 5 | 127.0006 | d5 | air |  |
| 6 | 47.4868 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 9.2129 | 5.1979 | air |  |
| 8 | -36.3151 | 0.7 | 1.713 / 53.9 | element 5 |
| 9 | 22.5495 | 0.6602 | air |  |
| 10 | 17.6537 | 2.1366 | 1.92286 / 20.9 | element 6 |
| 11 | 70.5091 | d11 | air |  |
| 12 | 49.2019 | 1.5759 | 1.62299 / 58.1 | element 7, asphere |
| 13 | -25.6617 | d13 | air | asphere |
| 14 | infinity | 0.8 | air | stop |
| 15 | 8.9895 | 3.7358 | 1.60602 / 57.4 | element 8, asphere |
| 16 | -23.0464 | 0.6011 | 1.80611 / 40.7 | element 9 |
| 17 | 10.7968 | d17 | air |  |
| 18 | 15.2392 | 2.9598 | 1.5168 / 64.2 | element 10 |
| 19 | -16.5307 | 0.4745 | air |  |
| 20 | -319.441 | 1.1 | 1.84666 / 23.8 | element 11, asphere |
| 21 | 14.2931 | 2.6353 | air |  |
| 22 | 20.4679 | 3.8261 | 1.6727 / 32.2 | element 12 |
| 23 | -17.4461 | 0.7 | 1.8042 / 46.5 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | 0 | 4.0844E-05 | 1.16725E-06 | 1.00452E-08 | 0 | 0 |
| 13 | 0 | 6.23327E-05 | 8.72583E-07 | 1.27905E-08 | 0 | 0 |
| 15 | 0.00749904 | 2.87864E-07 | -7.57882E-07 | 1.85991E-08 | -5.34654E-10 | 0 |
| 20 | 0 | -1.32368E-04 | -1.96725E-06 | 1.78704E-08 | -3.79119E-12 | -1.04689E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.2497 | mm | 0.049 | printed | TABLE-US-00070 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.25155 | mm | 0.057 | printed | TABLE-US-00070 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.8136 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00070 or the text next to it |
| f_2 | focal length | position 2 | 26.7697 | mm | 0.107 | printed | TABLE-US-00070 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.41954 | mm | 0.0977 | printed | TABLE-US-00070 or the text next to it |
| f_3 | focal length | position 3 | 58.4965 | mm | 0.234 | printed | TABLE-US-00070 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.64772 | mm | 0.143 | printed | TABLE-US-00070 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
