# Zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6

- lens: US9915811B2/table-26
- source: US9915811B2
- example: Table 26, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 43.87
- f_number: 4.6
- half_field_deg: 45.3 to 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system having first, second,
and fourth lens groups which move during zooming". It has 17 elements and 2 aspheric surfaces. The
focal length is 28.7 to 43.87 mm at f/4.6, with a half field of 45.3 to 32.3 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 4.6 | 45.3 | 23.113 | 4.67 | 24.124 | 65.850293 |
| 2 | 35 | 4.6 | 38.9 | 13.673 | 9.374 | 15.796 | 74.177394 |
| 3 | 43.87 | 4.6 | 32.3 | 6.142 | 16.484 | 5.82 | 84.152984 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.709 | 2.05 | 1.816 / 46.6 | element 1 |
| 2 | 27.2 | 0.2 | 1.52972 / 42.7 |  |
| 3 | 23.155 | 11.24 | air | asphere |
| 4 | 80.081 | 1.65 | 1.72916 / 54.7 | element 2 |
| 5 | 34.215 | 9.2 | air |  |
| 6 | -98.912 | 1.65 | 1.618 / 63.4 | element 3 |
| 7 | 50.268 | 4.76 | air |  |
| 8 | 53.858 | 8.75 | 1.6134 / 44.3 | element 4 |
| 9 | -139.418 | d9 | air |  |
| 10 | 56.72 | 4.15 | 1.54814 / 45.8 | element 5 |
| 11 | 416.325 | 3.23 | air |  |
| 12 | 125.462 | 1.5 | 1.8 / 29.9 | element 6 |
| 13 | 27.385 | 6.79 | 1.60342 / 38 | element 7 |
| 14 | -198.527 | 5.968 | air |  |
| 15 | 77.525 | 3.68 | 1.497 / 81.6 | element 8 |
| 16 | -124.041 | 1.64 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -184.268 | 1.5 | 1.83481 / 42.7 | element 9 |
| 19 | 35.239 | 3.64 | 1.68893 / 31.1 | element 10 |
| 20 | -726.166 | 1.67 | air |  |
| 21 | -140.451 | 1.5 | 1.738 / 32.3 | element 11 |
| 22 | 92.902 | 1.05 | air |  |
| 23 | 99.582 | 2.41 | 1.80518 / 25.4 | element 12 |
| 24 | -571.932 | d24 | air |  |
| 25 | 33.853 | 5.62 | 1.79952 / 42.2 | element 13 |
| 26 | infinity | 1.5 | 1.83481 / 42.7 | element 14 |
| 27 | 21.985 | 11.55 | 1.497 / 81.6 | element 15 |
| 28 | -56.304 | 0.75 | air |  |
| 29 | -1045.712 | 0.2 | 1.52972 / 42.7 | asphere |
| 30 | -1045.712 | 1.5 | 1.834 / 37.2 | element 16 |
| 31 | 35.798 | 7.54 | 1.48749 / 70.2 | element 17 |
| 32 | -86.473 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.945E-06 | 5.941E-10 | -7.814E-14 | -1.062E-15 |
| 29 | 0 | -3.313E-06 | 8.377E-10 | 6.548E-13 | 2.894E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00026 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 65.85 | mm | 0.263 | printed | TABLE-US-00026 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.3 deg, position 1 | 27.8 | mm | 0.556 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00026 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.18 | mm | 0.297 | printed | TABLE-US-00026 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 38.9 deg, position 2 | 27.8 | mm | 0.556 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 43.87 | mm | 0.175 | printed | TABLE-US-00026 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 84.16 | mm | 0.337 | printed | TABLE-US-00026 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.3 deg, position 3 | 27.8 | mm | 0.556 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, which surfaces belong to an element.
- The thin layers (n 1.52972) at surfaces 2 and 29 are aspheric resin layers on glass, not separate
  lenses.
