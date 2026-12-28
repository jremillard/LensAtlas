# Zoom lens, 16 elements, 16.48 to 58.2 mm, f/2.88 to 4.12

- lens: US10018814B2/example-10
- source: US10018814B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 58.2
- f_number: 2.88 to 4.12
- half_field_deg: 40.8 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical device and method for
manufacturing the zoom optical system". It has 16 elements and 7 aspheric surfaces. The focal length
is 16.48 to 58.2 mm at f/2.88 to 4.12, with a half field of 40.8 to 13.8 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.88 | 40.8 | 1 | 18.828 | 3 | 2.518 | 2.858 | 13.035 |
| 2 | 34.61 | 4 | 22.4 | 12.229 | 5.162 | 6.584 | 6.412 | 13.885 | 13.326 |
| 3 | 58.2 | 4.12 | 13.8 | 24.863 | 0.8 | 7.754 | 13.599 | 10.268 | 20.633 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.78243 | 1.5 | 1.94594 / 18 | element 1 |
| 2 | 35.86372 | 7.402 | 1.804 / 46.6 | element 2 |
| 3 | 189.18021 | d3 | air |  |
| 4 | 65.76146 | 1 | 1.804 / 46.6 | element 3 |
| 5 | 11.29701 | 9.472 | air |  |
| 6 | -33.17281 | 1 | 1.72903 / 54 | element 4, asphere |
| 7 | 76.054 | 0.811 | air | asphere |
| 8 | 77.87737 | 2.053 | 1.94594 / 18 | element 5 |
| 9 | -132.46424 | d9 | air |  |
| 10 | 47.23987 | 3.2 | 1.72903 / 54 | element 6, asphere |
| 11 | -56.29315 | 1.8 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 27.78078 | 3.6 | 1.48749 / 70.3 | element 7 |
| 14 | 56.24176 | 1 | 1.78472 / 25.6 | element 8 |
| 15 | 27.11197 | 1.2 | air |  |
| 16 | 53.80018 | 2.71 | 1.72903 / 54 | element 9, asphere |
| 17 | 13.92675 | 5.537 | 1.49782 / 82.6 | element 10 |
| 18 | -25.09848 | d18 | air |  |
| 19 | 45.339 | 1.837 | 1.49782 / 82.6 | element 11 |
| 20 | 1599.9608 | d20 | air |  |
| 21 | 45.65101 | 2.532 | 1.55332 / 71.7 | element 12, asphere |
| 22 | -1447.1091 | 1.5 | air | asphere |
| 23 | -452.24207 | 1 | 1.8208 / 42.7 | element 13 |
| 24 | 20.22114 | 2.4 | air | asphere |
| 25 | 28.39789 | 2.688 | 1.59319 / 67.9 | element 14 |
| 26 | 71.9235 | 4.215 | air |  |
| 27 | 27.166 | 4.2 | 1.48749 / 70.3 | element 15 |
| 28 | -4665.165 | d28 | air |  |
| 29 | -38.79932 | 0.9 | 1.71736 / 29.6 | element 16 |
| 30 | -56.54936 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.94676E-05 | 3.71757E-07 | -1.44242E-09 | -1.29921E-11 |
| 7 | 0 | -6.8791E-05 | 4.47896E-07 | -3.21751E-09 | 0 |
| 10 | 0 | -2.34156E-05 | -1.78545E-08 | 2.23796E-10 | -2.47091E-12 |
| 16 | 0 | 2.60151E-05 | 1.85464E-08 | 4.45711E-10 | -2.73163E-12 |
| 21 | 0 | -5.37696E-05 | -4.53146E-07 | 5.81104E-09 | -3.49284E-11 |
| 22 | 0 | -6.0716E-05 | -5.1019E-07 | 8.74421E-09 | -5.59878E-11 |
| 24 | 0 | -3.13598E-06 | 3.51177E-08 | -2.23705E-09 | 1.68047E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.035 | mm | 0.0521 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.8 deg, position 1 | 12.52 | mm | 0.25 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 34.61 | mm | 0.138 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.326 | mm | 0.0533 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 58.2 | mm | 0.233 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 20.633 | mm | 0.0825 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
