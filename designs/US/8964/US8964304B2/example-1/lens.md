# Zoom lens, 7 elements, 5.13 to 49.41 mm, f/3.56 to 5.77

- lens: US8964304B2/example-1
- source: US8964304B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.13 to 49.41
- f_number: 3.56 to 5.77
- half_field_deg: 33.01 to 4.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 7 elements and 6 aspheric surfaces. The focal length is 5.13 to 49.41 mm at
f/3.56 to 5.77, with a half field of 33.01 to 4.48 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.56 | 33.01 | 1.33 | 20.52 | 6.32 | 4.29 |
| 2 | 8.56 | 4.05 | 24.35 | 4.29 | 11.42 | 6.5 | 6.56 |
| 3 | 21.78 | 4.96 | 10.09 | 15.78 | 3.63 | 7.37 | 10.38 |
| 4 | 49.41 | 5.77 | 4.48 | 25.75 | 0.4 | 15.33 | 6.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.848 | 0.7 | 2.00069 / 25.5 | element 1 |
| 2 | 16.823 | 3.04 | 1.804 / 46.6 | element 2 |
| 3 | 169.01 | d3 | air |  |
| 4 | -45.145 | 0.7 | 1.864 / 40.6 | element 3, asphere |
| 5 | 5.6 | 1.52 | air | asphere |
| 6 | 8.492 | 1.6 | 1.95906 / 17.5 | element 4 |
| 7 | 15.319 | d7 | air |  |
| 8 | 4.758 | 1.28 | 1.58313 / 59.4 | element 5, asphere |
| 9 | -34.905 | 0.4 | air | asphere |
| 10 | 5.297 | 0.68 | 1.94595 / 18 | element 6 |
| 11 | 3.479 | 0.7 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 16.046 | 1.26 | 1.6935 / 53.2 | element 7, asphere |
| 14 | 393.282 | d14 | air | asphere |
| 15 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 0 | 0 | 1.06383E-06 | -1.4593E-08 | 7.14729E-11 | 0 |
| 5 | -0.495506 | -1.76485E-04 | 1.72153E-04 | -7.91343E-05 | 1.1994E-05 | 7.82138E-08 | -1.05403E-08 | 1.66656E-10 |
| 8 | -0.980727 | 0 | 1.86868E-06 | 0 | -1.03744E-05 | -4.85111E-07 | -1.92301E-06 | 0 |
| 9 | 0 | 0 | -2.94322E-04 | 0 | 4.63543E-05 | -2.12448E-05 | 0 | 0 |
| 13 | -2.81797 | -2.20563E-04 | -9.02156E-05 | 0 | 2.4607E-08 | -2.68077E-08 | 0 | 0 |
| 14 | 0 | 0 | -2.27433E-04 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.31 | mm | 0.0212 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.56 | mm | 0.0342 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.59 | mm | 0.0304 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 21.78 | mm | 0.0871 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 49.41 | mm | 0.198 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 7.81 | mm | 0.0312 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
