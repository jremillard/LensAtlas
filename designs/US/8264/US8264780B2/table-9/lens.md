# Zoom lens, 9 elements, 4 to 38.4 mm, f/3.2 to 6

- lens: US8264780B2/table-9
- source: US8264780B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 38.4
- f_number: 3.2 to 6
- half_field_deg: 42 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 9
elements and 6 aspheric surfaces. The focal length is 4 to 38.4 mm at f/3.2 to 6, with a half field
of 42 to 4.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4 | 3.2 | 42 | 0.5 | 9.585 | 2.205 | 2.614 | 0.592702 |
| 2 | 14.2 | 5.4 | 12.5 | 8.269 | 3.785 | 9.608 | 2.997 | 0.601828 |
| 3 | 38.4 | 6 | 4.7 | 17.328 | 1.05 | 11.936 | 2.3 | 0.606661 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.184 | 0.75 | 1.92286 / 20.9 | element 1 |
| 2 | 12.402 | 0.418 | air |  |
| 3 | 14.142 | 2.407 | 1.59282 / 68.6 | element 2 |
| 4 | -256.686 | d4 | air |  |
| 5 | infinity | 0.5 | 1.8042 / 46.5 | element 3 |
| 6 | 4.448 | 1.217 | air |  |
| 7 | 14.565 | 0.5 | 1.72916 / 54.7 | element 4 |
| 8 | 4.66 | 0.1 | air |  |
| 9 | 4.316 | 1.328 | 1.82115 / 24.1 | element 5, asphere |
| 10 | 9.493 | d10 | air | asphere |
| 11 | infinity | 0.15 | air | stop |
| 12 | 4.723 | 1.164 | 1.497 / 81.6 | element 6, asphere |
| 13 | -8.136 | 0.1 | air | asphere |
| 14 | 2.734 | 1.041 | 1.48749 / 70.4 | element 7 |
| 15 | 5.493 | 0.5 | 1.90366 / 31.3 | element 8 |
| 16 | 2.261 | d16 | air |  |
| 17 | 18 | 1.561 | 1.54358 / 55.7 | element 9, asphere |
| 18 | -14.509 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.56 | air |  |
| 21 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.061E-03 | -1.085E-04 | 8.721E-06 | -1.398E-06 |
| 10 | 0 | -1.595E-03 | 3.691E-05 | -1.425E-05 | 0 |
| 12 | -1 | -7.46E-04 | -5.929E-05 | 6.668E-05 | 0 |
| 13 | 0 | 6.823E-04 | -4.934E-05 | 6.107E-05 | 0 |
| 17 | 0 | 7.206E-04 | 9.302E-06 | -1.479E-05 | 5.324E-07 |
| 18 | 0 | 1.046E-03 | -8.29E-05 | -8.479E-06 | 3.582E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.0 deg, position 1 | 3.14 | mm | 0.0628 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 14.2 | mm | 0.0568 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.0071 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.5 deg, position 2 | 3.14 | mm | 0.0628 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 38.4 | mm | 0.154 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0192 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.7 deg, position 3 | 3.14 | mm | 0.0628 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_2` (calculated 0.601828): fB is printed 0.59 for every position; paraxial
  focus of the 3-decimal spaces is 0.602.
