# Zoom lens, 5 elements, 4.57 to 17.59 mm, f/2.95 to 6.62

- lens: US8879162B2/example-2
- source: US8879162B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.57 to 17.59
- f_number: 2.95 to 6.62
- half_field_deg: 44.63 to 12.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 5 elements and 8 aspheric surfaces. The focal length is 4.57 to 17.59 mm at
f/2.95 to 6.62, with a half field of 44.63 to 12.09 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.57 | 2.95 | 44.635 | 10.82 | 2.5 | 4.09 |
| 2 | 8.73 | 4.19 | 23.795 | 4.65 | 8.24 | 3.2 |
| 3 | 17.59 | 6.62 | 12.09 | 0.75 | 17.85 | 3.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.69 | 0.97 | 1.5311 / 55.91 | element 1, asphere |
| 2 | 4.548 | 1.53 | air | asphere |
| 3 | 7.2 | 1.4 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 14 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 3.485 | 1.58 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -8.823 | 0.1 | air | asphere |
| 8 | 13.204 | 1.3 | 1.63493 / 23.9 | element 4 |
| 9 | 3.229 | d9 | air | asphere |
| 10 | -30.863 | 1.6 | 1.5311 / 55.91 | element 5 |
| 11 | -7.43 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.43297E-04 | -1.63292E-05 | 1.04209E-07 | 0 |
| 2 | -0.884 | 5.69444E-04 | 7.10052E-05 | -7.41429E-07 | 0 |
| 3 | 0 | -1.24294E-03 | 0 | 0 | 0 |
| 4 | 0 | -1.11565E-03 | -2.47496E-05 | 9.40826E-07 | -3.84417E-08 |
| 6 | -0.127 | -1.22185E-03 | -9.42415E-05 | 5.18279E-06 | 0 |
| 7 | 0 | 3.56516E-03 | -3.76966E-04 | 3.79448E-05 | 0 |
| 9 | 0 | -9.21985E-05 | 7.33874E-04 | 0 | 0 |
| 11 | 0 | 8.45238E-04 | -1.29767E-05 | 1.82787E-07 | 1.96786E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.57 | mm | 0.0183 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 8.73 | mm | 0.0349 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 17.59 | mm | 0.0704 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
