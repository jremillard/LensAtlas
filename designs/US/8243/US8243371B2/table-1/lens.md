# Zoom lens, 11 elements, 5 to 73.01 mm, f/3.3 to 6

- lens: US8243371B2/table-1
- source: US8243371B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 73.01
- f_number: 3.3 to 6
- half_field_deg: 41.7 to 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 11
elements and 7 aspheric surfaces. The focal length is 5 to 73.01 mm at f/3.3 to 6, with a half field
of 41.7 to 3 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 3.3 | 41.7 | 0.535 | 14.878 | 2.529 | 4.775 | 0.594326 |
| 2 | 18 | 5.1 | 12.1 | 13.381 | 6.389 | 9.724 | 7.046 | 0.59909 |
| 3 | 73.01 | 6 | 3 | 26.958 | 1.4 | 16.189 | 2.3 | 0.599334 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.448 | 1 | 1.90366 / 31.3 | element 1 |
| 2 | 18.804 | 0.17 | air |  |
| 3 | 18.873 | 3.131 | 1.59282 / 68.6 | element 2 |
| 4 | 65.68 | 0.1 | air |  |
| 5 | 28.739 | 2.406 | 1.59282 / 68.6 | element 3 |
| 6 | 399.6 | d6 | air |  |
| 7 | 52.632 | 0.7 | 1.83481 / 42.7 | element 4 |
| 8 | 6.772 | 2.343 | air |  |
| 9 | -22.79 | 0.7 | 1.7725 / 49.6 | element 5 |
| 10 | 10.291 | 0.1 | air |  |
| 11 | 7.494 | 1.4 | 2.00178 / 19.3 | element 6, asphere |
| 12 | 17.158 | d12 | air | asphere |
| 13 | infinity | 0.6 | air | stop |
| 14 | 4.893 | 1.42 | 1.55332 / 71.7 | element 7, asphere |
| 15 | -15.359 | 0.1 | air | asphere |
| 16 | 5.483 | 1.2 | 1.497 / 81.6 | element 8 |
| 17 | 8.348 | 0.7 | 1.90366 / 31.3 | element 9 |
| 18 | 3.358 | d18 | air |  |
| 19 | 30.823 | 2.333 | 1.54358 / 55.7 | element 10, asphere |
| 20 | -7.032 | 0.1 | air | asphere |
| 21 | -7.115 | 0.7 | 1.60641 / 27.2 | element 11, asphere |
| 22 | -15.392 | d22 | air |  |
| 23 | infinity | 0.35 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.51 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -6.065E-04 | -2.753E-05 | -5.901E-08 | 0 |
| 12 | 0 | -3.782E-04 | -2.572E-05 | 1.966E-07 | 0 |
| 14 | -1 | -8.997E-06 | 5.688E-05 | -6.206E-06 | 0 |
| 15 | 0 | 2.937E-04 | 7.356E-05 | -9.332E-06 | 0 |
| 19 | 0 | 7.061E-04 | -4.537E-05 | 1.318E-06 | 0 |
| 20 | 0 | 1.846E-03 | -2.539E-05 | -1.967E-06 | 3.466E-08 |
| 21 | 0 | 1.2E-03 | 7.061E-06 | -1.84E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.7 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.009 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.1 deg, position 2 | 3.8 | mm | 0.076 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 73.01 | mm | 0.292 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0365 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.0 deg, position 3 | 3.8 | mm | 0.076 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_2` (calculated 0.59909): fB is printed rounded to 0.59 for all positions;
  paraxial focus of the printed spaces is 0.599.
