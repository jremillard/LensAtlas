# Zoom lens, 12 elements, 14.371 to 43.12 mm, f/3.6 to 5.75

- lens: US8189074B2/embodiment-25
- source: US8189074B2
- example: Embodiment 25, TABLE-US-00098 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.371 to 43.12
- f_number: 3.6 to 5.75
- half_field_deg: 40.78 to 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 12 elements and 3 aspheric surfaces. The focal length is 14.371
to 43.12 mm at f/3.6 to 5.75, with a half field of 40.78 to 14.1 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.3706 | 3.6007 | 40.7813 | 23.2602 | 2.46 | 2.8 | 10.5352 | 14.962468 |
| 2 | 25.6936 | 4.7006 | 23.3345 | 8.4145 | 3.1905 | 10.0335 | 7.3384 | 19.187244 |
| 3 | 43.1199 | 5.75075 | 14.1019 | 1.5391 | 2.7596 | 22.2951 | 2 | 23.425613 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.7758 | 1.1 | 1.82072 / 44.3 | element 1 |
| 2 | 12.9798 | 5.9667 | air |  |
| 3 | -98.1644 | 0.8 | 1.8042 / 46.5 | element 2 |
| 4 | 26.0857 | 0.15 | air |  |
| 5 | 19.7217 | 2.4473 | 1.94595 / 18 | element 3 |
| 6 | 45.826 | d6 | air |  |
| 7 | 14.3768 | 4.5 | 1.805 / 40.9 | element 4, asphere |
| 8 | 16.928 | d8 | air | asphere |
| 9 | 16.8037 | 0.7 | 1.92817 / 21.8 | element 5 |
| 10 | 9.2592 | 0.01 | 1.56732 / 42.8 | element 6 |
| 11 | 9.2592 | 2.7438 | 1.72918 / 54.7 | element 7 |
| 12 | -65.9758 | 0.6619 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -43.9873 | 0.6 | 1.77203 / 33.3 | element 8 |
| 15 | 13.5821 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | 13.5821 | 1.9452 | 1.84666 / 23.8 | element 10 |
| 17 | 42.6465 | d17 | air |  |
| 18 | 24.6556 | 4.2209 | 1.67212 / 53.5 | element 11 |
| 19 | -16.8342 | 2.3962 | air | asphere |
| 20 | -12.9218 | 0.8 | 1.75772 / 51.1 | element 12 |
| 21 | -59.7117 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 4.90501E-05 | 1.81313E-07 | 1.44948E-09 | -4.67024E-12 |
| 8 | 0 | 1.18002E-04 | 5.03323E-07 | 5.73806E-09 | 3.80432E-11 |
| 19 | 0 | 1.82411E-05 | 2.50638E-07 | -6.17574E-09 | 3.94938E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.3706 | mm | 0.0575 | printed | TABLE-US-00098 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.96257 | mm | 0.0599 | printed | TABLE-US-00098 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.7813 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00098 or the text next to it |
| f_2 | focal length | position 2 | 25.6936 | mm | 0.103 | printed | TABLE-US-00098 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.18737 | mm | 0.0767 | printed | TABLE-US-00098 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.3345 deg, position 2 | 11 | mm | 0.22 | printed | TABLE-US-00098 or the text next to it |
| f_3 | focal length | position 3 | 43.1199 | mm | 0.172 | printed | TABLE-US-00098 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23.42574 | mm | 0.0937 | printed | TABLE-US-00098 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.1019 deg, position 3 | 11 | mm | 0.22 | printed | TABLE-US-00098 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
