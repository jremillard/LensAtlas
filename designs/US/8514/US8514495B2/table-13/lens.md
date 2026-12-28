# Zoom lens, 6 elements, 4 to 11.4 mm, f/3.5 to 5.9

- lens: US8514495B2/table-13
- source: US8514495B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 11.4
- f_number: 3.5 to 5.9
- half_field_deg: 34.7 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 6 elements and 6 aspheric
surfaces. The focal length is 4 to 11.4 mm at f/3.5 to 5.9, with a half field of 34.7 to 10.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 4 | 3.5 | 34.7 | 8.378 | 2.187 | 3.174 | 1.000097 |
| 2 | 5.05 | 4 | 25.9 | 6.364 | 4.346 | 3.029 | 1.000317 |
| 3 | 11.4 | 5.9 | 10.8 | 0.292 | 1.187 | 12.26 | 1.00014 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.004 | 0.5 | 1.6968 / 55.5 | element 1 |
| 2 | 4.728 | 1.673 | air |  |
| 3 | 5.979 | 5.069 | 1.63548 / 23.9 | element 2 |
| 4 | 10.551 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.815 | 1.168 | 1.59201 / 67 | element 3, asphere |
| 7 | -7.943 | 0.4 | air | asphere |
| 8 | 28.696 | 0.705 | 1.60641 / 27.2 | element 4 |
| 9 | 4.875 | d9 | air |  |
| 10 | infinity | 0.952 | 1.54358 / 55.7 | element 5, asphere |
| 11 | -15.092 | d11 | air | asphere |
| 12 | 10.239 | 4.423 | 1.60641 / 27.2 | element 6, asphere |
| 13 | 8.5 | d13 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.415E-03 | 0 | 0 | 0 |
| 7 | 0 | 1.446E-03 | 0 | 0 | 0 |
| 10 | 0 | 5.525E-04 | -1.559E-04 | 9.051E-06 | 0 |
| 11 | 0 | 2.841E-04 | -4.881E-05 | 2.409E-06 | 0 |
| 12 | 0 | 1.304E-04 | 4.471E-04 | -7.823E-05 | 4.892E-06 |
| 13 | 0 | -5.8E-03 | 5.656E-03 | -1.023E-03 | 1.286E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.7 deg, position 1 | 2.3 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 5.05 | mm | 0.0202 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.9 deg, position 2 | 2.3 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 11.4 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.8 deg, position 3 | 2.3 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
