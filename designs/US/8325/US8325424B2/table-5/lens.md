# Zoom lens, 8 elements, 4.574 to 21.984 mm, f/3.18 to 5.42

- lens: US8325424B2/table-5
- source: US8325424B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.574 to 21.984
- f_number: 3.18 to 5.42
- half_field_deg: 42.99 to 9.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 4.574 to 21.984 mm at f/3.18 to 5.42,
with a half field of 42.99 to 9.96 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5741 | 3.17859 | 42.9885 | 0.5 | 14.2364 | 2.0453 | 4.9347 | 0.50353 |
| 2 | 9.4586 | 3.86582 | 21.6541 | 6.5541 | 6.0247 | 5.1834 | 5.1654 | 0.479864 |
| 3 | 21.984 | 5.42033 | 9.9636 | 13.4853 | 1.45 | 13.2422 | 2.5429 | 0.485136 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.20045 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 24.97099 | 2.9 | 1.72916 / 54.7 | element 2 |
| 3 | -75.266 | d3 | air | asphere |
| 4 | -30.93809 | 0.9 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.39301 | 1.4891 | air | asphere |
| 6 | 7.94718 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 16.31084 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.79974 | 2.5 | 1.85976 / 40.6 | element 5, asphere |
| 10 | -14.66516 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | 4.21186 | 0.6 | air |  |
| 12 | 35.77043 | 1.7 | 1.883 / 40.8 | element 7 |
| 13 | -12.04398 | d13 | air |  |
| 14 | 217.1811 | 1.8 | 1.58913 / 61.3 | element 8, asphere |
| 15 | -13.09408 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.11021E-05 | 5.76903E-08 | -1.20097E-09 | 7.11123E-12 |
| 4 | 0 | 2.30985E-04 | -2.75552E-06 | 1.66601E-08 | -7.35706E-11 |
| 5 | -3.84341 | 2.62504E-03 | -6.59135E-05 | 2.01477E-06 | -2.9063E-08 |
| 9 | -0.334609 | -2.42708E-04 | -1.34729E-05 | 2.29294E-06 | 2.49143E-07 |
| 14 | 0 | -7.38521E-05 | 2.41783E-05 | -1.21687E-06 | 2.41573E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5741 | mm | 0.0183 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50369 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.9885 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.4586 | mm | 0.0378 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.48002 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.6541 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 21.984 | mm | 0.0879 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.48548 | mm | 0.011 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.9636 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
