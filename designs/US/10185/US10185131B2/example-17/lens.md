# Zoom lens, 8 elements, 14.55 to 41.93 mm, f/3.63 to 5.78

- lens: US10185131B2/example-17
- source: US10185131B2
- example: Example 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.55 to 41.93
- f_number: 3.63 to 5.78
- half_field_deg: 40.42 to 14.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 14.55 to
41.93 mm at f/3.63 to 5.78, with a half field of 40.42 to 14.53 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 14.55 | 3.63 | 40.425 | 18.78 | 11.37 | 2.07 |
| 2 | 24.74 | 4.6 | 23.825 | 5.3 | 13.47 | 5.55 |
| 3 | 41.93 | 5.78 | 14.53 | 0.7 | 10.5 | 19.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.691 | 0.9 | 1.83481 / 42.71 | element 1 |
| 2 | 12.007 | 3.97 | air |  |
| 3 | 103.685 | 0.8 | 1.6935 / 53.21 | element 2 |
| 4 | 30.989 | 0.3 | air | asphere |
| 5 | 16.118 | 2.2 | 1.84666 / 23.78 | element 3 |
| 6 | 33.781 | d6 | air |  |
| 7 | 10.571 | 3.14 | 1.7432 / 49.34 | element 4, asphere |
| 8 | -50.17 | 1 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | -46.647 | 0.5 | 1.90366 / 31.32 | element 5 |
| 11 | 7.609 | 5.55 | 1.497 / 81.61 | element 6 |
| 12 | -14.05 | 1.7 | air | asphere |
| 13 | -21.889 | 1.62 | 1.94595 / 17.98 | element 7 |
| 14 | -17.211 | d14 | air |  |
| 15 | -13.283 | 1 | 1.497 / 81.61 | element 8, asphere |
| 16 | -537.461 | d16 | air | asphere |
| 17 | infinity | 2.6 | 1.51633 / 64.14 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 2.8538E-06 | -2.56958E-08 |
| 7 | 0 | -4.06783E-05 | -1.84936E-07 |
| 8 | 0.225 | 7.80403E-05 | -1.97323E-07 |
| 12 | 0 | 7.34005E-06 | 8.31748E-08 |
| 15 | 0 | 8.0847E-06 | -3.91991E-09 |
| 16 | 0 | 9.05557E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.55 | mm | 0.0582 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.425 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 24.74 | mm | 0.099 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 41.93 | mm | 0.168 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
