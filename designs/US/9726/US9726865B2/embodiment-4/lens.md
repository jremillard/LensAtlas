# Zoom lens, 16 elements, 36.11 to 79.07 mm, f/4.1

- lens: US9726865B2/embodiment-4
- source: US9726865B2
- example: Numerical Embodiment 4, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.11 to 79.07
- f_number: 4.1
- half_field_deg: 31.9 to 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
and 3 aspheric surfaces. The focal length is 36.11 to 79.07 mm at f/4.1, with a half field of 31.9
to 15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.11 | 4.1 | 31.9 | 4.76 | 20.427 | 4.552 | 5.828 | 48.06101 |
| 2 | 51.17 | 4.1 | 22.9 | 15.301 | 9.601 | 6.691 | 2.666 | 55.945983 |
| 3 | 79.07 | 4.1 | 15 | 43.289 | 2.513 | 9.23 | 2 | 58.898261 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28758.804 | 1.96 | 1.84666 / 23.8 | element 1 |
| 2 | 146.807 | 5.33 | 1.741 / 52.7 | element 2 |
| 3 | -2188.728 | 0.1 | air |  |
| 4 | 66.241 | 5.21 | 1.816 / 46.6 | element 3 |
| 5 | 132.631 | d5 | air |  |
| 6 | 125.752 | 1.8 | 1.72916 / 54.7 | element 4, asphere |
| 7 | 19.796 | 6.46 | air |  |
| 8 | -88.906 | 1.4 | 1.834 / 37.2 | element 5 |
| 9 | 49.851 | 0.1 | air |  |
| 10 | 33.761 | 7.5 | 1.8 / 29.9 | element 6 |
| 11 | -53.342 | 4.31 | air |  |
| 12 | -24.898 | 1.74 | 1.61272 / 58.7 | element 7 |
| 13 | -75.917 | d13 | air |  |
| 14 | infinity | 3.15 | air | stop |
| 15 | 51.946 | 4.9 | 1.603 / 65.5 | element 8 |
| 16 | -77.894 | 0.3 | air |  |
| 17 | 71.127 | 5.52 | 1.52501 / 70.4 | element 9, asphere |
| 18 | -25.145 | 1.5 | 1.80518 / 25.4 | element 10 |
| 19 | -38.032 | d19 | air |  |
| 20 | -36.761 | 4.99 | 1.72 / 50.2 | element 11 |
| 21 | -16.613 | 1.5 | 1.6516 / 58.5 | element 12 |
| 22 | 58.421 | 3.69 | air |  |
| 23 | -37.199 | 2.62 | 1.59551 / 39.2 | element 13 |
| 24 | -26.318 | d24 | air |  |
| 25 | 65.515 | 6.84 | 1.497 / 81.6 | element 14, asphere |
| 26 | -41.366 | 0.2 | air |  |
| 27 | -558.125 | 1.2 | 1.59551 / 39.2 | element 15 |
| 28 | 28.478 | 4.39 | 1.497 / 81.6 | element 16 |
| 29 | 103.934 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.024E-06 | -1.018E-09 | 1.014E-11 | -9.418E-15 |
| 17 | 0 | -5.414E-06 | -1.874E-08 | 1.547E-10 | -6.93E-13 |
| 25 | 0 | -7.578E-06 | 1.095E-08 | -7.537E-11 | 2.086E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.11 | mm | 0.144 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.06 | mm | 0.192 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.9 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 51.17 | mm | 0.205 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.95 | mm | 0.224 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.9 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 79.07 | mm | 0.316 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.9 | mm | 0.236 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.0 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
