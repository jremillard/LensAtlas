# Zoom lens, 11 elements, 9.18 to 17.64 mm, f/4.08 to 5.77

- lens: US8169714B2/example-2
- source: US8169714B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 9.18 to 17.64
- f_number: 4.08 to 5.77
- half_field_deg: 52.95 to 32.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens system and image pickup
apparatus using the same". It has 11 elements and 4 aspheric surfaces. The focal length is 9.18 to
17.64 mm at f/4.08 to 5.77, with a half field of 52.95 to 32.05 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d21 |
|---|---|---|---|---|---|
| 1 | 9.18 | 4.08 | 52.95 | 23.825 | 14.981 |
| 2 | 17.64 | 5.77 | 32.05 | 1.526 | 28.099 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 259.881 | 2.862 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 12.09 | 6.66 | air | asphere |
| 3 | -129.165 | 1.514 | 1.72 / 46.02 | element 2 |
| 4 | 16.241 | 3.975 | air |  |
| 5 | 26.845 | 4.244 | 1.7552 / 27.51 | element 3 |
| 6 | -84.436 | d6 | air |  |
| 7 | 200.319 | 1.488 | 1.72 / 43.69 | element 4 |
| 8 | -52.917 | 3.145 | air |  |
| 9 | infinity | 1.019 | air | stop |
| 10 | 11.325 | 1.699 | 1.717 / 47.92 | element 5 |
| 11 | 16.811 | 2.012 | air |  |
| 12 | 15.96 | 3.119 | 1.497 / 81.54 | element 6 |
| 13 | -24.642 | 0.215 | air |  |
| 14 | -27.181 | 2.085 | 1.883 / 40.76 | element 7 |
| 15 | 8.486 | 4.355 | 1.4875 / 70.23 | element 8 |
| 16 | 485.707 | 0.2 | air |  |
| 17 | 16.881 | 7.652 | 1.4875 / 70.23 | element 9 |
| 18 | -10.733 | 1 | 1.8061 / 40.92 | element 10 |
| 19 | 289.247 | 2.011 | air |  |
| 20 | 35.05 | 5.388 | 1.7432 / 49.34 | element 11, asphere |
| 21 | -42.199 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 224.787 | 5.577E-05 | -2.794E-07 | 6.255E-10 | -6.712E-13 | 0 |
| 2 | -0.319 | 1.256E-05 | 2.775E-07 | -5.365E-09 | -1.023E-11 | 8.892E-14 |
| 20 | 1.671 | -9.687E-06 | 6.555E-07 | -5.731E-10 | 4.395E-12 | 0 |
| 21 | -4.8048 | 4.627E-05 | 3.683E-07 | 3.16E-09 | 3.753E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.18 | mm | 0.0367 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.981 | mm | 0.0599 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52.95 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 17.64 | mm | 0.0706 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.099 | mm | 0.112 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 32.05 deg, position 2 | 10.82 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
