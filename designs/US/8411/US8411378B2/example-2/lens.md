# Zoom lens, 10 elements, 6.06 to 23.5 mm, f/1.85 to 3.77

- lens: US8411378B2/example-2
- source: US8411378B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.06 to 23.5
- f_number: 1.85 to 3.77
- half_field_deg: 39.72 to 10.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 10 elements and 6 aspheric surfaces. The focal length is 6.06 to 23.5 mm at
f/1.85 to 3.77, with a half field of 39.72 to 10.97 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d16 |
|---|---|---|---|---|---|---|
| 1 | 6.06 | 1.85 | 39.715 | 32.23 | 5.57 | 3.61 |
| 2 | 8.51 | 2.06 | 29.465 | 19.19 | 7.89 | 4.53 |
| 3 | 11.9 | 2.4 | 21.515 | 10.76 | 12.61 | 5.05 |
| 4 | 16.72 | 2.79 | 15.515 | 3.45 | 17.87 | 7.44 |
| 5 | 23.5 | 3.77 | 10.975 | 2.04 | 32.16 | 3.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -153.38 | 1.2 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 10.688 | 6.2 | air | asphere |
| 3 | 25.676 | 1.97 | 1.94595 / 17.98 | element 2 |
| 4 | 65.236 | d4 | air |  |
| 5 | infinity | 0.34 | air | stop |
| 6 | 19.232 | 2.01 | 1.7432 / 49.34 | element 3, asphere |
| 7 | -143.531 | 0.1 | air | asphere |
| 8 | 7.995 | 2.6 | 1.816 / 46.62 | element 4 |
| 9 | 13.368 | 0.86 | 1.80518 / 25.42 | element 5 |
| 10 | 5.94 | 1.98 | air |  |
| 11 | -500 | 0.7 | 1.72151 / 29.23 | element 6 |
| 12 | 13.109 | 2.5 | 1.51633 / 64.14 | element 7 |
| 13 | -18.855 | d13 | air | asphere |
| 14 | 27.081 | 2.9 | 1.72916 / 54.68 | element 8 |
| 15 | -22.521 | 0.7 | 1.7552 / 27.51 | element 9 |
| 16 | -85.481 | d16 | air |  |
| 17 | 42.501 | 1.5 | 1.58313 / 59.38 | element 10, asphere |
| 18 | 5293.592 | 1 | air |  |
| 19 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.37238E-05 | -6.54835E-07 | 4.03157E-09 | -1.09254E-11 |
| 2 | -0.946 | 5.66356E-05 | -2.14616E-07 | 0 | 0 |
| 6 | -1.084 | -1.19254E-05 | -5.23897E-07 | 0 | 0 |
| 7 | 0 | 1.80444E-06 | -4.52219E-07 | 0 | 0 |
| 13 | 0 | 2.49051E-05 | -8.13475E-07 | 0 | 0 |
| 17 | 0 | -9.38811E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.06 | mm | 0.0242 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.66 | mm | 0.0106 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.715 deg, position 1 | 4.63 | mm | 0.0926 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.51 | mm | 0.034 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.66 | mm | 0.0106 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 11.9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.66 | mm | 0.0106 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 16.72 | mm | 0.0669 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 2.66 | mm | 0.0106 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 23.5 | mm | 0.094 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 2.66 | mm | 0.0118 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 2.63614), `bf_2` (calculated 2.63702), `bf_3` (calculated
  2.62743), `bf_4` (calculated 2.62848), `bf_5` (calculated 2.60914): printed BF is the fixed
  spacing behind the last lens (the table adds up to it in air); the paraxial focus of the rounded
  table differs by a few hundredths.
