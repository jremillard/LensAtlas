# Zoom lens, 9 elements, 3.43 to 12.01 mm, f/3.19 to 5.48

- lens: US10809505B2/example-16
- source: US10809505B2
- example: Example 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.43 to 12.01
- f_number: 3.19 to 5.48
- half_field_deg: 65.19 to 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 9 aspheric surfaces. The focal length is 3.43 to 12.01 mm at f/3.19 to
5.48, with a half field of 65.19 to 17.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 3.43 | 3.19 | 65.195 | 25.67 | 2.4 | 3.8 | 1.11 |
| 2 | 6.42 | 3.95 | 33.335 | 9.55 | 5.2 | 4.96 | 1.86 |
| 3 | 12.01 | 5.48 | 17.8 | 1.5 | 12.18 | 6.43 | 0.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.355 | 1.4 | 1.72916 / 54.68 | element 1 |
| 2 | 10 | 5.72 | air |  |
| 3 | -53.459 | 1.6 | 1.53071 / 55.69 | element 2, asphere |
| 4 | 9.207 | 3.28 | air | conic |
| 5 | 44.236 | 2.65 | 1.63493 / 23.89 | element 3, asphere |
| 6 | -41.893 | d6 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 9.684 | 5.62 | 1.8061 / 40.92 | element 4, asphere |
| 9 | 45.95 | 0.72 | air | asphere |
| 10 | 17.157 | 0.85 | 1.84666 / 23.78 | element 5 |
| 11 | 5.901 | 2.06 | 1.497 / 81.61 | element 6 |
| 12 | -24.526 | d12 | air |  |
| 13 | 12.586 | 0.85 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 6.865 | d14 | air | asphere |
| 15 | 114.926 | 2.1 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -10.821 | d16 | air | asphere |
| 17 | 60.571 | 1.01 | 1.53071 / 55.69 | element 9 |
| 18 | -141.171 | 0.8 | air |  |
| 19 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.51 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -3.72931E-05 | 1.89572E-07 |
| 4 | -1.566 | 0 | 0 |
| 5 | 0 | 1.46434E-04 | -1.20274E-06 |
| 6 | 0 | 7.19595E-05 | -1.04935E-06 |
| 8 | 0 | -3.72E-05 | 5.60586E-08 |
| 9 | 0 | 1.42419E-04 | 1.69752E-06 |
| 13 | 0 | -1.31085E-03 | 2.14798E-05 |
| 14 | 0 | -1.21073E-03 | 1.32961E-05 |
| 15 | 0 | 8.70903E-04 | -1.54606E-05 |
| 16 | 0 | 1.33279E-03 | -1.88046E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.43 | mm | 0.0137 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 65.195 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 6.42 | mm | 0.0257 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 12.01 | mm | 0.048 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
