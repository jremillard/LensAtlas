# Zoom lens, 8 elements, 5.1 to 49.29 mm, f/4.12 to 6

- lens: US7817347B2/example-10
- source: US7817347B2
- example: Numerical Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 49.29
- f_number: 4.12 to 6
- half_field_deg: 41.16 to 4.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 8 elements and 8 aspheric surfaces. The focal length is 5.1 to 49.29 mm at f/4.12
to 6, with a half field of 41.16 to 4.36 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 4.12 | 41.155 | 0.3 | 15.23 | 6.24 | 5.43 |
| 2 | 14.79 | 5.47 | 14.145 | 8.98 | 6.15 | 9.07 | 8.89 |
| 3 | 49.29 | 6 | 4.355 | 20.04 | 1.55 | 15.52 | 3.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.897 | 0.2 | 2.0033 / 28.27 | element 1 |
| 2 | 14.779 | 4 | 1.43875 / 94.93 | element 2 |
| 3 | -49.691 | d3 | air | asphere |
| 4 | -31.866 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 5.725 | 2.4 | air | asphere |
| 6 | -117.803 | 1.6 | 2.0017 / 20.64 | element 4 |
| 7 | -10.489 | 0.6 | 1.7725 / 49.6 | element 5 |
| 8 | -1044.801 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 4.258 | 2.35 | 1.43875 / 94.93 | element 6, asphere |
| 11 | -16.042 | 0.1 | air | asphere |
| 12 | 4.743 | 0.7 | 2.11753 / 16.79 | element 7 |
| 13 | 3.502 | d13 | air | asphere |
| 14 | 53.061 | 1.6 | 1.76802 / 49.24 | element 8, asphere |
| 15 | -53.202 | d15 | air |  |
| 16 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.4 | air |  |
| 18 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.47118E-05 | -3.04634E-08 | 0 | 0 |
| 4 | 0 | 1.14452E-03 | -5.29437E-05 | 1.02645E-06 | -8.30318E-09 |
| 5 | 0 | 1.13134E-03 | 3.28374E-05 | -2.5648E-06 | -1.82504E-08 |
| 8 | 0 | -3.14067E-04 | -2.40621E-05 | 4.11703E-07 | -5.01045E-09 |
| 10 | 0 | -8.85261E-04 | -2.50159E-05 | -3.78209E-06 | -7.30617E-08 |
| 11 | 0 | 8.40012E-04 | -6.26357E-05 | 2.56818E-06 | -2.74502E-08 |
| 13 | 0 | 9.93954E-05 | 8.05403E-05 | 0 | 0 |
| 14 | 0.074 | -9.22032E-05 | 5.26721E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.76 | mm | 0.027 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.155 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 14.79 | mm | 0.0592 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.23 | mm | 0.0409 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 49.29 | mm | 0.197 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.82 | mm | 0.0246 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
