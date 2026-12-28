# Zoom lens, 9 elements, 5.8 to 33.82 mm, f/2.82 to 4.4

- lens: US7443605B2/example-3
- source: US7443605B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 33.82
- f_number: 2.82 to 4.4
- half_field_deg: 32.65 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens, imaging device,
and camera having imaging device". It has 9 elements and 4 aspheric surfaces. The focal length is
5.8 to 33.82 mm at f/2.82 to 4.4, with a half field of 32.65 to 6 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.82 | 32.65 | 0.8 | 26.017 | 4.709 | 3.738 | 1.10544 |
| 2 | 14.02 | 3.37 | 14.25 | 11.566 | 10.078 | 7.095 | 5.861 | 1.10068 |
| 3 | 33.82 | 4.4 | 6 | 20.455 | 1.4 | 16.361 | 7.118 | 1.094198 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.843 | 1 | 1.846664 / 23.78 | element 1 |
| 2 | 23.747 | 3 | 1.72916 / 54.68 | element 2 |
| 3 | 115.594 | d3 | air |  |
| 4 | 24.986 | 1 | 1.8061 / 33.27 | element 3 |
| 5 | 7.95 | 4.5 | air |  |
| 6 | -54.92 | 0.8 | 1.665564 / 54.76 | element 4, asphere |
| 7 | 11.465 | 0.792 | air | asphere |
| 8 | 12.402 | 2.3 | 1.846664 / 23.78 | element 5 |
| 9 | 52.581 | d9 | air |  |
| 10 | infinity | 0.9 | air | stop |
| 11 | 7.833 | 1.8 | 1.72916 / 54.68 | element 6 |
| 12 | 921.345 | 1.619 | air |  |
| 13 | 10.8 | 1.9 | 1.665564 / 54.76 | element 7, asphere |
| 14 | -165.351 | 0.7 | 1.846664 / 23.78 | element 8 |
| 15 | 6.287 | d15 | air |  |
| 16 | 15.403 | 2.15 | 1.804313 / 40.87 | element 9, asphere |
| 17 | -685.647 | d17 | air |  |
| 18 | infinity | 2.1 | 1.516798 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.18541E-04 | 8.06184E-06 | -1.07897E-07 | 4.65031E-10 |
| 7 | 0 | -2.46203E-04 | 8.939E-06 | -1.10179E-07 | 2.26746E-10 |
| 13 | 0 | -4.88653E-04 | -1.47325E-05 | 2.24287E-07 | -2.36196E-08 |
| 16 | 0 | -2.55388E-05 | 6.43758E-07 | -2.45517E-08 | 3.43076E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 14.02 | mm | 0.0561 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 33.82 | mm | 0.135 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
