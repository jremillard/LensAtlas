# Zoom lens, 12 elements, 24.72 to 116.4 mm, f/4.04 to 7.31

- lens: US11269165B2/example-2
- source: US11269165B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 116.4
- f_number: 4.04 to 7.31
- half_field_deg: 41.8 to 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus having the
same". It has 12 elements and 3 aspheric surfaces. The focal length is 24.72 to 116.4 mm at f/4.04
to 7.31, with a half field of 41.8 to 10.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d18 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.04 | 41.8 | 0.7 | 27.91 | 3.43 | 2.51 | 12.74 | 0.8 | 14.15 |
| 2 | 73.51 | 5.99 | 16.4 | 26.43 | 4.42 | 1.21 | 5.52 | 11.96 | 7.78 | 27.66 |
| 3 | 116.4 | 7.31 | 10.3 | 39.45 | 0.8 | 1.22 | 5.36 | 12.11 | 22.31 | 31.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | air |  |
| 2 | 56.604 | 5.09 | 1.59282 / 68.6 | element 1 |
| 3 | 300.042 | d3 | air |  |
| 4 | 132.928 | 1.15 | 2.0509 / 26.9 | element 2 |
| 5 | 18.521 | 7.53 | air |  |
| 6 | -41.495 | 0.9 | 1.497 / 81.5 | element 3 |
| 7 | 42.419 | 1.25 | air |  |
| 8 | 36.111 | 3.47 | 1.92286 / 20.9 | element 4 |
| 9 | 670.026 | d9 | air |  |
| 10 | 27.035 | 2.54 | 1.85883 / 30 | element 5 |
| 11 | -180.437 | 1.48 | air |  |
| 12 | 21.693 | 5.85 | 1.48749 / 70.2 | element 6 |
| 13 | -33.77 | 0.7 | 2.00069 / 25.5 | element 7 |
| 14 | 31.881 | 2.54 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 17.291 | 0.7 | 1.90043 / 37.4 | element 8 |
| 17 | 9.388 | 6.16 | 1.61881 / 63.9 | element 9 |
| 18 | -31.274 | d18 | air | asphere |
| 19 | 132.686 | 0.6 | 1.741 / 52.6 | element 10 |
| 20 | 17.363 | d20 | air |  |
| 21 | -45.424 | 1.8 | 1.5311 / 55.9 | element 11, asphere |
| 22 | -6598.957 | d22 | air | asphere |
| 23 | 116.299 | 3.5 | 1.92286 / 20.9 | element 12 |
| 24 | -168.312 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 18 | 0 | 3.44987E-05 | -2.35349E-07 | 2.95704E-09 | -1.16526E-10 | 8.76781E-13 |
| 21 | 0 | -4.51694E-05 | 1.26365E-07 | 1.24055E-09 | -2.14786E-11 | 9.63499E-14 |
| 22 | 0 | -5.11073E-05 | 2.11344E-07 | -7.26896E-10 | -1.97768E-12 | 1.61057E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.15 | mm | 0.0566 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.8 deg, position 1 | 19.9 | mm | 0.398 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 73.51 | mm | 0.294 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.66 | mm | 0.111 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.4 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 116.4 | mm | 0.466 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.01 | mm | 0.124 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.3 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_2` (calculated 22.157): the printed height is that without distortion.
