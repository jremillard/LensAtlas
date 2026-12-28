# Zoom lens, 10 elements, 10.3 to 17.46 mm, f/3.6 to 4

- lens: US9720212B2/example-2
- source: US9720212B2
- example: Example 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 17.46
- f_number: 3.6 to 4
- half_field_deg: 55.52 to 38.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SONY CORPORATION from the patent "Variable focal length lens system and image pickup
unit". It has 10 elements and 4 aspheric surfaces. The focal length is 10.3 to 17.46 mm at f/3.6 to
4, with a half field of 55.52 to 38.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.598 | 55.524 | 18.2 | 2.2 | 6.279 | 16.160131 |
| 2 | 14 | 3.798 | 45.178 | 7.663 | 2.228 | 6.251 | 20.513255 |
| 3 | 17.46 | 4 | 38.633 | 1.855 | 2.262 | 6.217 | 24.577363 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.1327 | 1.8 | 1.8042 / 46.5 | element 1, asphere |
| 2 | 15.609 | 7.79 | air |  |
| 3 | -166.1898 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 15.0839 | 0.15 | 1.52421 / 51.4 | element 3 |
| 5 | 14.1544 | 3.82 | air | asphere |
| 6 | 23.1992 | 6 | 1.71736 / 29.5 | element 4 |
| 7 | -173.849 | d7 | air |  |
| 8 | 12.6607 | 0.75 | 1.91082 / 35.3 | element 5 |
| 9 | 7.843 | 3.95 | 1.58913 / 61.2 | element 6 |
| 10 | -39.7982 | 1 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -94.1194 | 1 | 1.55332 / 71.7 | element 7 |
| 13 | 39.3323 | d13 | air | asphere |
| 14 | 29.7065 | 4.25 | 1.55332 / 71.7 | element 8 |
| 15 | -12.6172 | 1.72 | air | asphere |
| 16 | -40.902 | 0.8 | 1.91082 / 35.3 | element 9 |
| 17 | 20.5384 | 0.6 | air |  |
| 18 | 34.1119 | 3.12 | 1.497 / 81.6 | element 10 |
| 19 | -33.9471 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.275 | 4.25436E-05 | -1.2806E-07 | 2.90672E-10 | -2.67812E-13 |
| 5 | 0 | 4.81249E-05 | -1.0206E-06 | 5.38838E-09 | -1.98595E-11 |
| 13 | 0 | 8.27487E-05 | -3.70385E-06 | 1.8969E-07 | -4.71357E-09 |
| 15 | 0 | 1.44962E-04 | 1.29064E-07 | 3.54513E-09 | -3.82904E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.163 | mm | 0.0647 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.515 | mm | 0.0821 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 17.46 | mm | 0.0698 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.579 | mm | 0.0983 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
