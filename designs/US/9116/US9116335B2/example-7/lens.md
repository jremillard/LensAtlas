# Zoom lens, 12 elements, 5.04 to 104.99 mm, f/3.22 to 6.36

- lens: US9116335B2/example-7
- source: US9116335B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.04 to 104.99
- f_number: 3.22 to 6.36
- half_field_deg: 34.06 to 2.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 6 aspheric surfaces. The focal length is 5.04 to 104.99
mm at f/3.22 to 6.36, with a half field of 34.06 to 2.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.04 | 3.22 | 34.06 | 0.24 | 19.95 | 5.63 | 2.12 | 7.29 |
| 2 | 29.32 | 4.36 | 7.53 | 24.62 | 2.59 | 4.5 | 3.08 | 17.26 |
| 3 | 104.99 | 6.36 | 2.11 | 36.21 | 0.1 | 1.13 | 29.58 | 3.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.324 | 0.65 | 1.85146 / 24 | element 1 |
| 2 | 37.266 | 3 | 1.497 / 81.5 | element 2 |
| 3 | -1428.064 | 0.2 | air |  |
| 4 | 33.602 | 2.23 | 1.6968 / 55.5 | element 3 |
| 5 | 107.379 | d5 | air |  |
| 6 | 55.404 | 0.65 | 1.6968 / 55.5 | element 4 |
| 7 | 6.552 | 4.2 | air |  |
| 8 | -22.845 | 0.5 | 1.48749 / 70.2 | element 5 |
| 9 | 8.323 | 0.2 | air |  |
| 10 | 7.382 | 2.1 | 1.6355 / 23.9 | element 6, asphere |
| 11 | 19.349 | d11 | air | asphere |
| 12 | 5.008 | 1.5 | 1.58313 / 59.4 | element 7, asphere |
| 13 | 11.173 | 0.58 | air | asphere |
| 14 | infinity | 0 | air | stop |
| 15 | 13.416 | 0.7 | 1.60737 / 27 | element 8, asphere |
| 16 | 5.444 | 0.6 | air | asphere |
| 17 | 7.508 | 1.4 | 1.51823 / 58.9 | element 9 |
| 18 | 31.719 | 0 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | -607.242 | 1 | 1.6 / 60 | element 10 |
| 21 | -44.511 | d21 | air |  |
| 22 | 20.12 | 1.85 | 1.7725 / 49.6 | element 11 |
| 23 | -19.678 | 0.5 | 1.80518 / 25.4 | element 12 |
| 24 | 742.217 | d24 | air |  |
| 25 | infinity | 1 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | -0.14446 | -4.30587E-04 | 1.02379E-05 | -4.16173E-07 | 1.81788E-08 | -4.33929E-10 |
| 11 | -11.0632 | -1.73479E-04 | 1.47628E-06 | 2.48821E-07 | -5.79043E-09 | -1.18708E-10 |
| 12 | 0.435934 | -9.99054E-04 | -9.95838E-06 | -2.84094E-07 | -3.38893E-07 | 5.2945E-08 |
| 13 | -23.3257 | 2.61657E-04 | 2.64226E-05 | 9.10594E-06 | -1.45053E-06 | 1.75141E-07 |
| 15 | 1.46252 | 5.8998E-04 | 9.99875E-05 | -1.41772E-05 | 4.5178E-07 | 4.21404E-08 |
| 16 | 0.696492 | 2.53457E-03 | -6.06921E-05 | -1.90801E-06 | -1.13544E-06 | 8.28676E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04 | mm | 0.0202 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 9.31 | mm | 0.0372 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 29.32 | mm | 0.117 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 19.28 | mm | 0.0771 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 104.99 | mm | 0.42 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 5.96 | mm | 0.0525 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 8.7898), `bf_2` (calculated 18.7369), `bf_3` (calculated 5.38184). The patent means
  something else, or the number was misread.
