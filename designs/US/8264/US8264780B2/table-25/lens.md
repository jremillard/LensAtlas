# Zoom lens, 9 elements, 4 to 38.4 mm, f/3.4 to 6

- lens: US8264780B2/table-25
- source: US8264780B2
- example: Table 25, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 38.4
- f_number: 3.4 to 6
- half_field_deg: 41.3 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 9
elements and 6 aspheric surfaces. The focal length is 4 to 38.4 mm at f/3.4 to 6, with a half field
of 41.3 to 4.4 degrees. The table gives 3 positions.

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
| 1 | 4 | 3.4 | 41.3 | 0.4 | 10.135 | 3.636 | 2 | 0.590351 |
| 2 | 14.2 | 4.9 | 11.8 | 10.99 | 3.728 | 6.707 | 4.25 | 0.591251 |
| 3 | 38.4 | 6 | 4.4 | 18.852 | 1.2 | 11.619 | 2.5 | 0.597166 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.048 | 0.75 | 1.92286 / 20.9 | element 1 |
| 2 | 13.734 | 0.453 | air |  |
| 3 | 15.892 | 2.731 | 1.59282 / 68.6 | element 2 |
| 4 | -122.857 | d4 | air |  |
| 5 | 37.756 | 0.6 | 1.883 / 40.8 | element 3 |
| 6 | 5.003 | 1.677 | air |  |
| 7 | -24.273 | 0.5 | 1.72916 / 54.7 | element 4 |
| 8 | 5.384 | 0.1 | air |  |
| 9 | 4.424 | 1.338 | 1.82115 / 24.1 | element 5, asphere |
| 10 | 15.405 | d10 | air | asphere |
| 11 | infinity | 0.6 | air | stop |
| 12 | 4.028 | 1.25 | 1.497 / 81.6 | element 6, asphere |
| 13 | -7.71 | 0.1 | air | asphere |
| 14 | 3.409 | 1 | 1.48749 / 70.4 | element 7 |
| 15 | 7.666 | 0.58 | 1.90366 / 31.3 | element 8 |
| 16 | 2.545 | d16 | air |  |
| 17 | 18 | 1.2 | 1.54358 / 55.7 | element 9, asphere |
| 18 | -31.576 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.56 | air |  |
| 21 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -9.612E-04 | -1.088E-04 | 9.351E-06 | -1.11E-06 |
| 10 | 0 | 9.882E-06 | 3.788E-05 | -8.101E-06 | 0 |
| 12 | -1 | -6.722E-04 | 1.249E-04 | -3.846E-05 | 0 |
| 13 | 0 | 8.586E-04 | 6.848E-05 | -3.273E-05 | 0 |
| 17 | 0 | -8.137E-04 | -1.13E-04 | -2.904E-05 | 1.654E-06 |
| 18 | 0 | -8.264E-04 | -1.718E-04 | -1.885E-05 | 1.181E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.3 deg, position 1 | 3.04 | mm | 0.0608 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 14.2 | mm | 0.0568 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.0071 | printed | TABLE-US-00025 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.8 deg, position 2 | 3.04 | mm | 0.0608 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 38.4 | mm | 0.154 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0192 | printed | TABLE-US-00025 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.4 deg, position 3 | 3.04 | mm | 0.0608 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
