# Zoom lens, 12 elements, 6.05 to 29.96 mm, f/3.06 to 5.9

- lens: US8018659B2/example-4
- source: US8018659B2
- example: Numerical Example 4, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.05 to 29.96
- f_number: 3.06 to 5.9
- half_field_deg: 36.4 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 12 elements and 8 aspheric surfaces. The focal
length is 6.05 to 29.96 mm at f/3.06 to 5.9, with a half field of 36.4 to 7.2 degrees. The table
gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.05039 | 3.0564 | 36.4 | 0.59926 | 9.92449 | 9.3694 | 2.93279 | 5.22433 |
| 2 | 13.53414 | 4.1881 | 16 | 5.32689 | 5.19984 | 5.00235 | 7.34767 | 5.17489 |
| 3 | 29.95972 | 5.9 | 7.2 | 9.1235 | 1.40021 | 1.19989 | 14.82686 | 1.49978 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.471 | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 12.9962 | 2.8 | air |  |
| 3 | infinity | 10.8 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 19.2835 | 2.8 | 1.883 / 40.76 | element 2, asphere |
| 6 | -16.8921 | 0.1 | 1.63494 / 23.22 | element 3, asphere |
| 7 | -35.4351 | d7 | air | asphere |
| 8 | 75.9305 | 0.5 | 1.83481 / 42.71 | element 4 |
| 9 | 10.5861 | 1.5 | air | asphere |
| 10 | -13.7278 | 0.5 | 1.8061 / 40.92 | element 5 |
| 11 | 13.0118 | 1.4 | 1.94595 / 17.98 | element 6 |
| 12 | -115.5205 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 7.9132 | 2.5 | 1.83481 / 42.71 | element 7, asphere |
| 15 | -30.7581 | 0.15 | air | asphere |
| 16 | 9.7936 | 1.6 | 1.6968 / 55.53 | element 8 |
| 17 | -102.6373 | 0.5 | 2.00069 / 25.46 | element 9 |
| 18 | 5.4145 | d18 | air |  |
| 19 | 10.1411 | 1.6 | 1.5254 / 56.25 | element 10, asphere |
| 20 | 59.8729 | d20 | air |  |
| 21 | -14.7089 | 0.6 | 2.14352 / 17.77 | element 11, asphere |
| 22 | 33.2642 | 2.2 | 1.48749 / 70.23 | element 12 |
| 23 | -7.5004 | 0.6 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0.0655 | -1.8786E-05 | -5.1022E-08 | -2.0153E-08 |
| 6 | -0.0017 | -3.1676E-05 | -9.6311E-07 | 2.1464E-08 |
| 7 | -0.0518 | 4.6312E-05 | 3.3508E-08 | -3.3276E-08 |
| 9 | -0.9593 | 1.3237E-04 | 4.4415E-06 | 2.0304E-07 |
| 14 | -0.6103 | -9.4698E-05 | 5.3709E-06 | 2.2063E-08 |
| 15 | -0.2133 | 7.8028E-05 | 8.2038E-06 | -7.1469E-08 |
| 19 | 0.0476 | -2.688E-04 | 1.9804E-05 | -7.9341E-07 |
| 21 | 0.2918 | 2.5142E-04 | -3.6396E-05 | 1.2752E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05039 | mm | 0.0242 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.79999 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.4 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 13.53414 | mm | 0.0541 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.79999 | mm | 0.00677 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.0 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 29.95972 | mm | 0.12 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.79999 | mm | 0.015 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
