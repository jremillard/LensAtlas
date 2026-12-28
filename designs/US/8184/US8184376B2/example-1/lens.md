# Zoom lens, 6 elements, 4.63 to 16.22 mm, f/2.87 to 6.01

- lens: US8184376B2/example-1
- source: US8184376B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 16.22
- f_number: 2.87 to 6.01
- half_field_deg: 39.94 to 12.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three unit zoom lens and image pickup
apparatus equipped with same". It has 6 elements and 5 aspheric surfaces. The focal length is 4.63
to 16.22 mm at f/2.87 to 6.01, with a half field of 39.94 to 12.33 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.63 | 2.87 | 39.935 | 12.7 | 2.5 | 2.86 |
| 2 | 7.32 | 3.59 | 26.34 | 6.97 | 5.36 | 2.7 |
| 3 | 16.22 | 6.01 | 12.33 | 1.6 | 14.4 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -75.732 | 0.8 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 6.159 | 2.19 | air | asphere |
| 3 | 8.286 | 1.26 | 1.92286 / 18.9 | element 2 |
| 4 | 12.932 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.218 | 1.58 | 1.58313 / 59.38 | element 3, asphere |
| 7 | -11.614 | 0.1 | air | asphere |
| 8 | 6.02 | 1.5 | 1.92286 / 18.9 | element 4 |
| 9 | 2.854 | d9 | air |  |
| 10 | -10 | 0.8 | 1.52542 / 55.78 | element 5 |
| 11 | -12.633 | 0.1 | air |  |
| 12 | 1570.615 | 1.68 | 1.52542 / 55.78 | element 6 |
| 13 | -7.877 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.63164E-04 | -1.44594E-05 | -1.79441E-07 | 6.44702E-09 |
| 2 | 0.604 | 3.55946E-04 | 8.82553E-06 | -1.63344E-06 | -4.0367E-08 |
| 6 | -2.032 | 9.55124E-04 | -3.47908E-05 | -1.61349E-05 | -2.39598E-06 |
| 7 | 0 | -1.90243E-04 | 5.16487E-05 | -3.86916E-05 | 0 |
| 13 | -4.289 | -3.77823E-04 | 6.57896E-06 | -1.39603E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.51 | mm | 0.018 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.935 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 7.32 | mm | 0.0293 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.35 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 16.22 | mm | 0.0649 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.65 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 3.66545): printed BF 3.65 is d13 plus plates in air; the
  paraxial focus of the rounded table is 3.665.
