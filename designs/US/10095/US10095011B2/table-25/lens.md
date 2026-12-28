# Zoom lens, 16 elements, 16.46 to 48.83 mm, f/2.9

- lens: US10095011B2/table-25
- source: US10095011B2
- example: Table 25, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.46 to 48.83
- f_number: 2.9
- half_field_deg: 42 to 16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
and 4 aspheric surfaces. The focal length is 16.46 to 48.83 mm at f/2.9, with a half field of 42 to
16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 16.46 | 2.9 | 42 | 2.705 | 18.415 | 5.4 | 37.999279 |
| 2 | 28 | 2.9 | 26.7 | 15.344 | 8.171 | 2.706 | 50.329013 |
| 3 | 48.83 | 2.9 | 16 | 31.455 | 1.949 | 1.328 | 63.793209 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.5 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 73.519 | 8.462 | 1.72916 / 54.7 | element 2 |
| 3 | 304.903 | 0.2 | air |  |
| 4 | 60.688 | 5.923 | 1.7725 / 49.6 | element 3 |
| 5 | 161.892 | d5 | air |  |
| 6 | 86.058 | 0.1 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 58.801 | 1.3 | 1.883 / 40.8 | element 5 |
| 8 | 14.57 | 9.529 | air |  |
| 9 | -38.221 | 1.1 | 1.83481 / 42.7 | element 6 |
| 10 | 55.568 | 0.409 | air |  |
| 11 | 38.746 | 4.172 | 1.6727 / 32.1 | element 7 |
| 12 | -36.033 | 1.772 | air |  |
| 13 | -22.626 | 1.2 | 1.7725 / 49.6 | element 8 |
| 14 | 47.795 | 3.389 | 1.84666 / 23.8 | element 9 |
| 15 | -59.998 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 49.468 | 4.476 | 1.497 / 81.6 | element 10 |
| 18 | -64.113 | 2.929 | air |  |
| 19 | 33.222 | 6.545 | 1.59522 / 67.7 | element 11 |
| 20 | -68.705 | 3.78 | air | asphere |
| 21 | -22.884 | 2.166 | 1.883 / 40.8 | element 12 |
| 22 | 2043.815 | d22 | air |  |
| 23 | 52.417 | 5.595 | 1.497 / 81.6 | element 13 |
| 24 | -33.69 | 0.63 | air |  |
| 25 | -465.995 | 1.2 | 1.80518 / 25.4 | element 14 |
| 26 | 64.554 | 6.002 | 1.497 / 81.6 | element 15 |
| 27 | -56.912 | 0.3 | air |  |
| 28 | -280.996 | 4.563 | 1.51633 / 64.1 | element 16, asphere |
| 29 | -52.84 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.497E-05 | -2.589E-08 | 2.711E-11 | 6.306E-15 |
| 20 | 0 | -7.6E-06 | -2.893E-08 | -1.241E-11 | -2.149E-14 |
| 28 | 0 | -2.06E-05 | -2.998E-08 | 9.527E-11 | 0 |
| 29 | 0 | -1.301E-06 | -1.052E-08 | 1.135E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.46 | mm | 0.0658 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | TABLE-US-00025 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.0 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.33 | mm | 0.201 | printed | TABLE-US-00025 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.7 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 48.83 | mm | 0.195 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.79 | mm | 0.255 | printed | TABLE-US-00025 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.0 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
