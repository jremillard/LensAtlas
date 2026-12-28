# Zoom lens, 7 elements, 5.168 to 24.335 mm, f/3.27 to 6.24

- lens: US8325424B2/table-26
- source: US8325424B2
- example: Table 26, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.168 to 24.335
- f_number: 3.27 to 6.24
- half_field_deg: 38.2 to 9.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 4 aspheric surfaces. The focal length is 5.168 to 24.335 mm at f/3.27 to 6.24,
with a half field of 38.2 to 9.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1685 | 3.2682 | 38.1988 | 0.6 | 17.4325 | 2.4468 | 5.6931 | 0.509969 |
| 2 | 11.22 | 4.15816 | 18.9234 | 8.7177 | 7.1763 | 7.1761 | 5.2289 | 0.484622 |
| 3 | 24.3347 | 6.23804 | 9.007 | 12.8658 | 1.3 | 17.7813 | 2.3842 | 0.500358 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.86466 | 2.5 | 1.72916 / 54.7 | element 1 |
| 2 | 134.8414 | d2 | air |  |
| 3 | -248.2668 | 1.2 | 1.85976 / 40.6 | element 2, asphere |
| 4 | 5.75364 | 1.94 | air | asphere |
| 5 | 8.39253 | 1.7 | 1.94595 / 18 | element 3 |
| 6 | 14.57504 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 4.61391 | 2.5 | 1.77377 / 47.2 | element 4, asphere |
| 9 | -92.73069 | 0.4 | 1.80518 / 25.5 | element 5 |
| 10 | 4.14814 | 0.5 | air |  |
| 11 | 16.8312 | 1.8 | 1.72916 / 54.7 | element 6 |
| 12 | -14.51842 | d12 | air |  |
| 13 | 165.0859 | 1.8 | 2.0017 / 20.6 | element 7, asphere |
| 14 | -32.87752 | d14 | air |  |
| 15 | infinity | 1 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.3448E-04 | -9.96145E-07 | 0 | 0 |
| 4 | -3.3615 | 2.01372E-03 | -3.87027E-05 | 1.15749E-06 | -1.4679E-08 |
| 8 | -0.295367 | -2.26495E-04 | 2.36597E-05 | -8.11256E-06 | 8.89822E-07 |
| 13 | 0 | 3.02355E-05 | 2.23022E-06 | -5.36111E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1685 | mm | 0.0207 | printed | TABLE-US-00026 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5101 | mm | 0.006 | printed | TABLE-US-00026 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.1988 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 11.22 | mm | 0.0449 | printed | TABLE-US-00026 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.48494 | mm | 0.006 | printed | TABLE-US-00026 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.9234 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 24.3347 | mm | 0.0973 | printed | TABLE-US-00026 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50099 | mm | 0.0122 | printed | TABLE-US-00026 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.007 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
