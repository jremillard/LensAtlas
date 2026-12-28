# Zoom lens, 12 elements, 5.16 to 74.61 mm, f/3.54 to 5.77

- lens: US8953251B2/example-4
- source: US8953251B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.16 to 74.61
- f_number: 3.54 to 5.77
- half_field_deg: 33.14 to 2.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 12 elements and 4 aspheric surfaces. The focal length is 5.16 to 74.61 mm at
f/3.54 to 5.77, with a half field of 33.14 to 2.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.16 | 3.54 | 33.14 | 0.51 | 5.19 | 19.83 | 10.82 | 3.58 |
| 2 | 12.65 | 4.63 | 17.03 | 4.88 | 2.55 | 7.81 | 16.16 | 10.25 |
| 3 | 74.61 | 5.77 | 2.97 | 16.89 | 0.73 | 1.04 | 29.23 | 3.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.833 | 0.88 | 1.84666 / 23.9 | element 1 |
| 2 | 19.904 | 4.38 | 1.48749 / 70.2 | element 2 |
| 3 | -374.792 | 0.06 | air |  |
| 4 | 21.129 | 2.63 | 1.83481 / 42.7 | element 3 |
| 5 | 128.748 | d5 | air |  |
| 6 | 346.613 | 0.88 | 1.85135 / 40.1 | element 4 |
| 7 | 6.613 | 3.38 | air | asphere |
| 8 | -14.185 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 17.357 | 0.19 | air |  |
| 10 | 14.353 | 2 | 1.95906 / 17.5 | element 6 |
| 11 | -72.939 | d11 | air |  |
| 12 | infinity | 9 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | 9.136 | 2.13 | 1.55332 / 71.7 | element 7, asphere |
| 15 | -58.793 | 1 | air | asphere |
| 16 | infinity | 1.25 | air | stop |
| 17 | 8.992 | 0.63 | 1.90366 / 31.3 | element 8 |
| 18 | 6.67 | 1.75 | air |  |
| 19 | 92.448 | 3.25 | 1.58313 / 59.4 | element 9, asphere |
| 20 | -7.058 | 0.5 | 1.834 / 37.2 | element 10 |
| 21 | -20.616 | 0.75 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | 11.299 | 0.63 | 1.7725 / 49.6 | element 11 |
| 24 | 8.39 | 2.63 | 1.48749 / 70.2 | element 12 |
| 25 | 59.941 | d25 | air |  |
| 26 | infinity | 0.38 | 1.51633 / 64.1 |  |
| 27 | infinity | 1.63 | air |  |
| 28 | infinity | 0.63 | 1.51633 / 64.1 |  |
| 29 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.237193 | -1.02322E-04 | -1.87083E-06 | 1.29457E-08 | -1.54018E-09 |
| 14 | 0.171627 | -1.86911E-04 | 1.30969E-06 | -3.87465E-07 | 2.76372E-08 |
| 15 | 0 | -1.36039E-05 | 2.90982E-06 | -4.01768E-07 | 3.38589E-08 |
| 19 | 165.06 | 5.45353E-05 | 2.68368E-06 | -1.59015E-07 | 1.74965E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.16 | mm | 0.0206 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.14 deg, position 1 | 3.37 | mm | 0.0674 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.65 | mm | 0.0506 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.03 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 74.61 | mm | 0.298 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.97 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_1` (calculated 0.442493), `bf_2` (calculated 0.421252), `bf_3` (calculated
  0.352508): printed BF 0.50 is just the last tabulated spacing to the image plane, not a computed
  paraxial focus, which lies short of it at this position.
- **Doubtful values** `ih_1` (calculated 3.00276), `ih_2` (calculated 3.79117): the printed height
  is that without distortion.
