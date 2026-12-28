# Zoom lens, 12 elements, 5.06 to 24.29 mm, f/1.62 to 2.94

- lens: US8976459B2/example-5
- source: US8976459B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 1.62 to 2.94
- half_field_deg: 38.17 to 8.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 4 aspheric surfaces. The focal length is 5.06 to 24.29 mm at f/1.62 to
2.94, with a half field of 38.17 to 8.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 1.62 | 38.175 | 0.3 | 20.63 | 1.2 | 1.68 | 3.92 |
| 2 | 11.08 | 2.13 | 19.395 | 6.8 | 7.04 | 2.12 | 2.46 | 6.4 |
| 3 | 24.29 | 2.94 | 8.81 | 16 | 1.49 | 12.45 | 1.2 | 2.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.874 | 0.6 | 1.84666 / 23.78 | element 1 |
| 2 | 23 | 3.32 | 1.72916 / 54.68 | element 2 |
| 3 | -1623.95 | d3 | air |  |
| 4 | 160.47 | 0.7 | 1.883 / 40.76 | element 3 |
| 5 | 8.129 | 4.44 | air |  |
| 6 | -19.449 | 0.6 | 1.883 / 40.76 | element 4 |
| 7 | 137.985 | 0.2 | air |  |
| 8 | 27.973 | 1.56 | 1.92286 / 18.9 | element 5 |
| 9 | -57.426 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 8.864 | 2.18 | 1.8061 / 40.92 | element 6, asphere |
| 12 | -504.359 | 0.1 | air | asphere |
| 13 | 9.101 | 1.87 | 1.883 / 40.76 | element 7 |
| 14 | 26.858 | 0.4 | 1.8081 / 22.76 | element 8 |
| 15 | 5.256 | 1.68 | air |  |
| 16 | -272.485 | 0.4 | 1.6398 / 34.46 | element 9 |
| 17 | 5.823 | 2.07 | 1.58313 / 59.38 | element 10 |
| 18 | -14.409 | d18 | air | asphere |
| 19 | -20.194 | 0.4 | 1.58313 / 59.38 | element 11 |
| 20 | -72.3 | d20 | air |  |
| 21 | 13.496 | 1.9 | 1.52542 / 55.78 | element 12, asphere |
| 22 | -212.583 | d22 | air |  |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -1.31263E-04 | 2.485E-07 | -2.76236E-08 |
| 12 | 0 | 7.34259E-05 | 5.97819E-07 | -1.52721E-08 |
| 18 | 0 | 1.82493E-05 | 2.52488E-06 | -1.36211E-07 |
| 21 | 0 | -3.92135E-05 | -4.80291E-08 | 5.71453E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.08 | mm | 0.0443 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
