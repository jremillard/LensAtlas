# Zoom lens, 8 elements, 4.6 to 34.8 mm, f/2.06 to 7

- lens: US8213092B2/embodiment-3
- source: US8213092B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6 to 34.8
- f_number: 2.06 to 7
- half_field_deg: 35.67 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 4 aspheric surfaces. The focal length is 4.6 to 34.8 mm
at f/2.06 to 7, with a half field of 35.67 to 6.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.6 | 2.06 | 35.67 | 23.62 | 1.32 | 4.45 | 2.01 |
| 2 | 17.75 | 3.83 | 12.32 | 2.53 | 10.7 | 6.79 | 5.93 |
| 3 | 34.8 | 7 | 6.35 | 1.11 | 13.95 | 22.58 | 2.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -49.193 | 1 | 1.84862 / 40 | element 1, asphere |
| 2 | 6.764 | 2.69 | air | asphere |
| 3 | 13.411 | 1.8 | 1.92286 / 18.9 | element 2 |
| 4 | 32.05 | d4 | air |  |
| 5 | infinity | -0.6 | air | stop |
| 6 | 9.501 | 2.2 | 1.84862 / 40 | element 3, asphere |
| 7 | 35732.396 | 0.38 | air | asphere |
| 8 | 8.427 | 2.4 | 1.7432 / 49.3 | element 4 |
| 9 | -11.098 | 0.9 | 2.0033 / 28.3 | element 5 |
| 10 | 5.837 | 1.3 | air |  |
| 11 | 25.654 | 1.4 | 1.7725 / 49.6 | element 6 |
| 12 | -16.14 | 0 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 0.1 | air |  |
| 15 | -106.989 | 0.65 | 1.883 / 40.8 | element 7 |
| 16 | 35.455 | d16 | air |  |
| 17 | 15.245 | 1.8 | 1.7725 / 49.6 | element 8 |
| 18 | -133.537 | d18 | air |  |
| 19 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -102.46 | -5.95762E-08 | -1.59125E-06 | 2.18339E-08 | -6.54406E-11 |
| 2 | -1.37079 | 3.17924E-04 | -9.03382E-07 | -1.05501E-07 | 1.83889E-09 |
| 6 | -0.0329727 | -8.51747E-05 | -5.47206E-07 | -1.00077E-08 | -1.23893E-09 |
| 7 | -5281810 | -4.86617E-05 | -2.25856E-06 | 5.22847E-08 | -2.81583E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.64 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.67 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 17.75 | mm | 0.071 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.64 | mm | 0.00888 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.32 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 34.8 | mm | 0.139 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.64 | mm | 0.0174 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.35 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.83562), `ih_2` (calculated 3.79924): the printed height
  is that without distortion.
- **Doubtful value** `bf_3` (calculated 0.615353): printed BF 0.64 is a fixed nominal value for all
  positions; the paraxial focus of the rounded table differs slightly.
