# Zoom lens, 10 elements, 10.3 to 17.46 mm, f/3.6 to 4

- lens: US9720212B2/example-1
- source: US9720212B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 17.46
- f_number: 3.6 to 4
- half_field_deg: 55.52 to 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SONY CORPORATION from the patent "Variable focal length lens system and image pickup
unit". It has 10 elements and 4 aspheric surfaces. The focal length is 10.3 to 17.46 mm at f/3.6 to
4, with a half field of 55.52 to 38.9 degrees. The table gives 3 positions.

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
| 1 | 10.3 | 3.6 | 55.524 | 18.9 | 2.2 | 5.28 | 18.711444 |
| 2 | 14.446 | 3.8 | 44.431 | 6.736 | 2.653 | 4.827 | 23.388432 |
| 3 | 17.46 | 4 | 38.903 | 1.5 | 2.531 | 4.949 | 27.066919 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.6111 | 1.8 | 1.883 / 40.8 | element 1, asphere |
| 2 | 15.6992 | 7.61 | air |  |
| 3 | -295.8593 | 1.2 | 1.8042 / 46.5 | element 2 |
| 4 | 18.3669 | 0.15 | 1.52421 / 51.4 | element 3 |
| 5 | 19 | 5.19 | air | asphere |
| 6 | 29.7423 | 6 | 1.7552 / 27.5 | element 4 |
| 7 | -371.9387 | d7 | air |  |
| 8 | 14.1157 | 0.75 | 1.91082 / 35.3 | element 5 |
| 9 | 8.0114 | 4 | 1.65844 / 50.9 | element 6 |
| 10 | -60.6241 | 1 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -102.4114 | 1 | 1.497 / 81.6 | element 7 |
| 13 | 36.0581 | d13 | air | asphere |
| 14 | 20.1023 | 4.49 | 1.618 / 63.3 | element 8 |
| 15 | -10.3835 | 0.52 | air | asphere |
| 16 | -14.9245 | 0.8 | 1.91082 / 35.3 | element 9 |
| 17 | 21.3111 | 0.71 | air |  |
| 18 | 60.2211 | 3.28 | 1.497 / 81.6 | element 10 |
| 19 | -17.4924 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.314 | 4.31224E-05 | -1.3222E-07 | 2.99819E-10 | -2.7839E-13 |
| 5 | 0 | 7.10349E-05 | -8.42565E-07 | 4.41042E-09 | -1.13098E-11 |
| 13 | 0 | 6.38833E-05 | -2.64152E-06 | 1.53106E-07 | -3.47671E-09 |
| 15 | 0 | 1.96739E-04 | 3.07661E-07 | 6.00068E-10 | 1.86436E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.733 | mm | 0.0749 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14.446 | mm | 0.0578 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.418 | mm | 0.0937 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.46 | mm | 0.0698 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 27.103 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
