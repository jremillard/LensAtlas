# Zoom lens, 9 elements, 14.23 to 40.81 mm, f/3.63 to 5.78

- lens: US10185131B2/example-10
- source: US10185131B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.23 to 40.81
- f_number: 3.63 to 5.78
- half_field_deg: 41.49 to 14.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 14.23 to
40.81 mm at f/3.63 to 5.78, with a half field of 41.49 to 14.93 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 14.23 | 3.63 | 41.495 | 20.56 | 8.92 | 2 |
| 2 | 24.17 | 4.6 | 24.525 | 8.4 | 9.46 | 7 |
| 3 | 40.81 | 5.78 | 14.93 | 2 | 9.11 | 17.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.057 | 0.9 | 1.94595 / 17.98 | element 1 |
| 2 | 18.425 | 5.03 | air |  |
| 3 | -91.203 | 0.9 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 23.802 | 0.73 | air | asphere |
| 5 | 21.263 | 4.36 | 1.94595 / 17.98 | element 3 |
| 6 | 453.435 | d6 | air |  |
| 7 | 9.075 | 4 | 1.497 / 81.61 | element 4, asphere |
| 8 | 30.835 | 0.5 | air | asphere |
| 9 | 17.493 | 2.81 | 1.497 / 81.61 | element 5 |
| 10 | -39.971 | 1.5 | 2.00069 / 25.46 | element 6 |
| 11 | -110.808 | 2.21 | air |  |
| 12 | infinity | 1.11 | air | stop |
| 13 | 202.05 | 2.57 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -5.693 | 0.9 | 1.8061 / 40.92 | element 8 |
| 15 | -28.174 | d15 | air |  |
| 16 | -8.2 | 0.9 | 1.497 / 81.61 | element 9 |
| 17 | -27.873 | d17 | air | asphere |
| 18 | infinity | 2.6 | 1.51633 / 64.14 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.59276E-05 | 1.99652E-07 | -8.25523E-11 | 0 |
| 4 | 0 | 4.04778E-07 | 2.43332E-07 | 0 | 0 |
| 7 | 0 | -2.55059E-05 | 8.52278E-08 | 0 | 0 |
| 8 | 0 | 9.22418E-05 | 8.19004E-07 | 0 | 0 |
| 13 | 0 | -1.18119E-05 | 2.82565E-06 | -2.01219E-07 | 9.46323E-09 |
| 17 | 0 | -3.6629E-06 | 2.52548E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.23 | mm | 0.0569 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.495 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 24.17 | mm | 0.0967 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 40.81 | mm | 0.163 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
