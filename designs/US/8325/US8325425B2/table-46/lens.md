# Zoom lens, 8 elements, 6.798 to 44.462 mm, f/3.39 to 5.95

- lens: US8325425B2/table-46
- source: US8325425B2
- example: Table 46, TABLE-US-00046 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.798 to 44.462
- f_number: 3.39 to 5.95
- half_field_deg: 31.83 to 4.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 6.798 to 44.462 mm at f/3.39 to 5.95,
with a half field of 31.83 to 4.82 degrees. The table gives 3 positions.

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
| 1 | 6.798 | 3.39347 | 31.8253 | 0.6 | 16.5617 | 2.2867 | 6.1665 | 0.489415 |
| 2 | 14.4234 | 4.04095 | 15.2211 | 6.5818 | 6.2213 | 4.3897 | 7.8084 | 0.495587 |
| 3 | 44.4619 | 5.95026 | 4.8154 | 17.0242 | 1 | 17.0896 | 1.5064 | 0.499613 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.52601 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 16.32565 | 3.2 | 1.72916 / 54.7 | element 2 |
| 3 | 207.7315 | d3 | air |  |
| 4 | -58.8845 | 1.1 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 6.29064 | 1.2774 | air | asphere |
| 6 | 8.20213 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 14.57504 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.28717 | 2.5 | 1.85135 / 40.1 | element 5, asphere |
| 10 | 8.64793 | 0.4 | 1.92286 / 20.9 | element 6 |
| 11 | 3.51077 | 0.5 | air |  |
| 12 | 9.89324 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | 270.2438 | d13 | air |  |
| 14 | 11.85559 | 1.8 | 1.62299 / 58.1 | element 8, asphere |
| 15 | -149.1825 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.54676E-04 | -4.85701E-06 | 9.08996E-08 | -5.94484E-10 |
| 5 | -3.54307 | 1.75093E-03 | -3.51461E-05 | 7.02807E-07 | -2.8524E-09 |
| 9 | -0.449859 | 1.95364E-04 | 3.06104E-05 | -5.88023E-06 | 6.62772E-07 |
| 14 | 0 | -2.47044E-05 | 1.82158E-05 | -1.04997E-06 | 2.22666E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.798 | mm | 0.0272 | printed | TABLE-US-00046 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4894 | mm | 0.006 | printed | TABLE-US-00046 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.8253 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00046 or the text next to it |
| f_2 | focal length | position 2 | 14.4234 | mm | 0.0577 | printed | TABLE-US-00046 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.49563 | mm | 0.00721 | printed | TABLE-US-00046 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.2211 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00046 or the text next to it |
| f_3 | focal length | position 3 | 44.4619 | mm | 0.178 | printed | TABLE-US-00046 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49986 | mm | 0.0222 | printed | TABLE-US-00046 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.8154 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00046 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
