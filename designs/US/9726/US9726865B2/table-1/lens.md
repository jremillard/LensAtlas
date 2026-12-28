# Zoom lens, 16 elements, 28.86 to 105 mm, f/3.6 to 5.4

- lens: US9726865B2/table-1
- source: US9726865B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.86 to 105
- f_number: 3.6 to 5.4
- half_field_deg: 38.1 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
and 3 aspheric surfaces. The focal length is 28.86 to 105 mm at f/3.6 to 5.4, with a half field of
38.1 to 11.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.86 | 3.6 | 38.1 | 3.114 | 16.013 | 1.743 | 9.206 | 47.336699 |
| 2 | 55.03 | 4.5 | 21 | 19.092 | 7.623 | 6.033 | 4.916 | 59.708429 |
| 3 | 105 | 5.4 | 11.4 | 34.569 | 1.507 | 8.618 | 2.331 | 73.964948 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 410.171 | 1.96 | 1.84666 / 23.8 | element 1 |
| 2 | 83.215 | 5.64 | 1.816 / 46.6 | element 2 |
| 3 | -1277.157 | 0.1 | air |  |
| 4 | 50.036 | 4.65 | 1.7725 / 49.6 | element 3 |
| 5 | 105.613 | d5 | air |  |
| 6 | 143.187 | 0.2 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 95.477 | 1.1 | 1.883 / 40.8 | element 5 |
| 8 | 14.866 | 5.36 | air |  |
| 9 | -46.875 | 0.82 | 1.816 / 46.6 | element 6 |
| 10 | 45.209 | 0.6 | air |  |
| 11 | 30.677 | 4.71 | 1.76182 / 26.5 | element 7 |
| 12 | -31.071 | 0.96 | air |  |
| 13 | -20.644 | 1.03 | 1.816 / 46.6 | element 8 |
| 14 | -45.551 | d14 | air |  |
| 15 | infinity | 0.9 | air | stop |
| 16 | 29.977 | 3.95 | 1.72916 / 54.7 | element 9 |
| 17 | -291.473 | 0.1 | air |  |
| 18 | 33.388 | 1.05 | 1.68893 / 31.1 | element 10 |
| 19 | 12.573 | 5.49 | 1.497 / 81.6 | element 11 |
| 20 | -156.076 | d20 | air |  |
| 21 | -38.549 | 0.8 | 1.72916 / 54.7 | element 12 |
| 22 | 25.901 | 2 | 1.84666 / 23.8 | element 13 |
| 23 | 158.139 | d23 | air |  |
| 24 | 50.113 | 5.61 | 1.58913 / 60.9 | element 14, asphere |
| 25 | -23.973 | 0.8 | air | asphere |
| 26 | -120.116 | 1 | 1.8061 / 33.3 | element 15 |
| 27 | 18.582 | 5.74 | 1.72916 / 54.7 | element 16 |
| 28 | 155.537 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.615E-05 | -1.303E-08 | -1.688E-11 | 3.724E-13 |
| 24 | 0 | -1.841E-05 | -5.053E-09 | 1.403E-10 | -9.226E-14 |
| 25 | 0 | 9.006E-06 | -4.436E-09 | -7.175E-11 | 7.279E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.86 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 47.34 | mm | 0.189 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.1 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 55.03 | mm | 0.22 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.71 | mm | 0.239 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.0 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.97 | mm | 0.296 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.4 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
