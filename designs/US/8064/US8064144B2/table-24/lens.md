# Zoom lens, 12 elements, 4.73 to 105.202 mm, f/2.94 to 5.23

- lens: US8064144B2/table-24
- source: US8064144B2
- example: Table 24, TABLE-US-00024 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.73 to 105.202
- f_number: 2.94 to 5.23
- half_field_deg: 39.17 to 1.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.73 to 105.202 mm at f/2.94 to
5.23, with a half field of 39.17 to 1.92 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.73 | 2.93911 | 39.1735 | 0.6545 | 28.6039 | 6.5672 | 5.6364 | 0.37011 |
| 2 | 32.3327 | 3.38403 | 6.37 | 25.5975 | 3.0484 | 6.0613 | 12.0401 | 0.370018 |
| 3 | 105.2017 | 5.23447 | 1.9176 | 32.6534 | 1.3091 | 26.5797 | 0.6665 | 0.368987 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.32568 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 31.96732 | 6 | 1.497 / 81.6 | element 2 |
| 3 | -465.9576 | 0.15 | air |  |
| 4 | 31.02235 | 3.2 | 1.60311 / 60.7 | element 3 |
| 5 | 70.6161 | d5 | air |  |
| 6 | 101.5309 | 0.7 | 1.90366 / 31.3 | element 4 |
| 7 | 7.8689 | 4.7 | air |  |
| 8 | -20.55497 | 0.8 | 1.66547 / 55.2 | element 5, asphere |
| 9 | 31.47034 | 0.85 | air | asphere |
| 10 | 20.42499 | 2.45 | 1.92286 / 20.9 | element 6 |
| 11 | -33.42648 | 0.6 | 1.83481 / 42.7 | element 7 |
| 12 | 140.4163 | d12 | air |  |
| 13 | infinity | 2.3 | air | stop |
| 14 | 8.34831 | 1.9 | 1.6968 / 55.5 | element 8 |
| 15 | 53.23219 | 2.25 | air |  |
| 16 | 10.0129 | 1.58 | 1.66547 / 55.2 | element 9, asphere |
| 17 | -22.10466 | 0.5 | 1.71736 / 29.5 | element 10 |
| 18 | 6.46268 | d18 | air |  |
| 19 | 13.27992 | 3.8 | 1.60602 / 57.4 | element 11, asphere |
| 20 | -10.79685 | 0.6 | 1.68893 / 31.2 | element 12 |
| 21 | -52.08229 | d21 | air |  |
| 22 | infinity | 1.5 | 1.51633 / 64 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -6.51516 | 1.83172E-04 | -2.80928E-06 | 3.42057E-08 | 9.87349E-10 | -3.74201E-11 |
| 9 | 19.6222 | 1.46869E-04 | -5.98441E-06 | 1.36308E-07 | -3.03194E-09 | -4.21254E-12 |
| 16 | 0 | -3.48709E-04 | -1.57547E-06 | -9.11687E-07 | 4.51561E-08 | 0 |
| 19 | 0 | -7.49537E-06 | 1.22932E-06 | -1.00174E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.73 | mm | 0.0189 | printed | TABLE-US-00024 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.1735 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00024 or the text next to it |
| f_2 | focal length | position 2 | 32.3327 | mm | 0.129 | printed | TABLE-US-00024 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.36999 | mm | 0.0162 | printed | TABLE-US-00024 or the text next to it |
| f_3 | focal length | position 3 | 105.2017 | mm | 0.421 | printed | TABLE-US-00024 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.36998 | mm | 0.0526 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
