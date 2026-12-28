# Zoom lens, 13 elements, 6.69 to 130.75 mm, f/2.06 to 4.12

- lens: US11314065B2/example-1
- source: US11314065B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.69 to 130.75
- f_number: 2.06 to 4.12
- half_field_deg: 36.1 to 1.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 6.69 to 130.75 mm at f/2.06 to 4.12, with a
half field of 36.1 to 1.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.69 | 2.06 | 36.1 | 0.97 | 40.4 | 14.69 | 2.34 | 14.52 |
| 2 | 43.97 | 3.6 | 5.86 | 30.22 | 11.15 | 1.34 | 6.26 | 23.94 |
| 3 | 130.75 | 4.12 | 1.97 | 39.96 | 1.41 | 1.34 | 20.07 | 10.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.076 | 1.43 | 1.90366 / 31.3 | element 1 |
| 2 | 37.549 | 6.55 | 1.497 / 81.5 | element 2 |
| 3 | -427.274 | 0.17 | air |  |
| 4 | 37.663 | 3.51 | 1.497 / 81.5 | element 3 |
| 5 | 139.59 | d5 | air |  |
| 6 | 217.94 | 0.9 | 1.90366 / 31.3 | element 4 |
| 7 | 11.63 | 5.91 | air |  |
| 8 | -32.878 | 2.92 | 1.963 / 24.1 | element 5 |
| 9 | -14.758 | 0.74 | 1.804 / 46.5 | element 6 |
| 10 | 31.381 | 0.17 | air |  |
| 11 | 23.136 | 2.59 | 1.963 / 24.1 | element 7 |
| 12 | 149.908 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 11.99 | 5.13 | 1.58313 / 59.4 | element 8, asphere |
| 15 | -96.919 | 4.22 | air | asphere |
| 16 | 55.161 | 0.84 | 1.9165 / 31.6 | element 9 |
| 17 | 10.258 | 4.57 | air |  |
| 18 | 18.012 | 2.35 | 1.497 / 81.5 | element 10 |
| 19 | -44.048 | d19 | air |  |
| 20 | 28.314 | 1.98 | 1.60342 / 38 | element 11 |
| 21 | -53.097 | 0.73 | air |  |
| 22 | -18.201 | 0.6 | 1.59551 / 39.2 | element 12 |
| 23 | 15.391 | 0.64 | air |  |
| 24 | 17.012 | 4.31 | 1.48749 / 70.2 | element 13 |
| 25 | -15.207 | d25 | air |  |
| 26 | infinity | 0.92 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 14 | -0.346301 | -1.45222E-05 |
| 15 | 0 | 2.23251E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.69 | mm | 0.0268 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 16.12 | mm | 0.0645 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.1 deg, position 1 | 4.52 | mm | 0.0904 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 43.97 | mm | 0.176 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 25.54 | mm | 0.102 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 130.75 | mm | 0.523 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.74 | mm | 0.0654 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
