# Zoom lens, 13 elements, 8.16 to 25.29 mm, f/4.08

- lens: US11221463B2/example-12
- source: US11221463B2
- example: Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.16 to 25.29
- f_number: 4.08
- half_field_deg: 57.87 to 23.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 8 aspheric surfaces. The focal length is 8.16 to 25.29 mm at f/4.08,
with a half field of 57.87 to 23.02 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d9 | d19 |
|---|---|---|---|---|---|---|
| 1 | 8.16 | 4.08 | 57.865 | 24.72 | 26.17 | 1 |
| 2 | 14.37 | 4.08 | 38.24 | 7.28 | 14.79 | 14.65 |
| 3 | 25.29 | 4.08 | 23.015 | 0.3 | 5.35 | 37.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.605 | 2.4 | 1.7725 / 49.6 | element 1 |
| 2 | 17.301 | 4.6 | air |  |
| 3 | 22.128 | 2.5 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 11.67 | 11.73 | air | asphere |
| 5 | -21.896 | 1.8 | 1.437 / 95.1 | element 3 |
| 6 | -378.606 | 5.31 | 1.90043 / 37.37 | element 4 |
| 7 | -39.979 | d7 | air |  |
| 8 | 18.418 | 1.81 | 1.55332 / 71.68 | element 5, asphere |
| 9 | 23.267 | d9 | air | asphere |
| 10 | infinity | 1.3 | air | stop |
| 11 | 14.287 | 6.52 | 1.497 / 81.54 | element 6, asphere |
| 12 | -57.203 | 2.46 | air | asphere |
| 13 | 53.169 | 2.02 | 1.437 / 95.1 | element 7 |
| 14 | 263.283 | 1 | 1.816 / 46.62 | element 8 |
| 15 | 21.983 | 1.32 | air |  |
| 16 | 24.381 | 4.94 | 1.497 / 81.61 | element 9 |
| 17 | -11.089 | 0.9 | 1.816 / 46.62 | element 10 |
| 18 | 15.047 | 4.68 | 1.54072 / 47.23 | element 11 |
| 19 | -17.884 | d19 | air |  |
| 20 | 59.389 | 4.8 | 1.4971 / 81.56 | element 12, asphere |
| 21 | -25.563 | 1 | air | asphere |
| 22 | -38.631 | 1.5 | 2.001 / 29.13 | element 13 |
| 23 | -113.853 | 15.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -4.17562E-05 | 5.0506E-08 | -1.43082E-14 | -2.77994E-13 | 0 |
| 4 | -0.806 | -8.72078E-05 | 7.4951E-08 | -1.05384E-10 | -6.10678E-13 | -3E-17 |
| 8 | 0 | -1.01247E-05 | 4.96396E-08 | 0 | 0 | 0 |
| 9 | 0 | -1.4548E-07 | 9.2358E-08 | 0 | 0 | 0 |
| 11 | 0 | -1.68944E-05 | 1.11512E-08 | -9.4858E-11 | 0 | 0 |
| 12 | 0 | 2.56298E-05 | 2.06034E-09 | 1.57289E-12 | 0 | 0 |
| 20 | 0 | 1.31551E-05 | -1.80123E-08 | 0 | 0 | 0 |
| 21 | 0 | 4.82435E-05 | -7.82303E-08 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.865 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 14.37 | mm | 0.0575 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 25.29 | mm | 0.101 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
