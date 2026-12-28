# Zoom lens, 11 elements, 4.53 to 33.38 mm, f/3.84 to 6.34

- lens: US8441556B2/example-3
- source: US8441556B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.53 to 33.38
- f_number: 3.84 to 6.34
- half_field_deg: 44.66 to 6.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and image pickup
apparatus equipped with same". It has 11 elements and 6 aspheric surfaces. The focal length is 4.53
to 33.38 mm at f/3.84 to 6.34, with a half field of 44.66 to 6.66 degrees. The table gives 5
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.53 | 3.84 | 44.66 | 0.25 | 25.53 | 2.11 | 6.8 | 1.75 |
| 2 | 15.58 | 5.1 | 13.575 | 7.72 | 6.25 | 8.98 | 4.24 | 2.75 |
| 3 | 69.68 | 6.19 | 3.26 | 24.19 | 0.84 | 6.28 | 7.98 | 8.92 |
| 4 | 10.05 | 4.58 | 21.09 | 3.24 | 9.77 | 6.27 | 4.5 | 3.13 |
| 5 | 33.38 | 6.34 | 6.655 | 15.85 | 3.23 | 7.27 | 4.48 | 11.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.238 | 0.7 | 1.902 / 25.1 | element 1 |
| 2 | 22.363 | 2.5 | 1.497 / 81.54 | element 2 |
| 3 | 192.012 | 0.1 | air |  |
| 4 | 26.001 | 1.75 | 1.61272 / 58.72 | element 3 |
| 5 | 78.421 | d5 | air |  |
| 6 | 67.426 | 0.3 | 1.883 / 40.76 | element 4 |
| 7 | 5.953 | 3.7 | air |  |
| 8 | -11.983 | 0.4 | 1.864 / 40.58 | element 5, asphere |
| 9 | 54.032 | 0.07 | air | asphere |
| 10 | 20.608 | 1.79 | 1.92286 / 18.9 | element 6 |
| 11 | -37.075 | d11 | air |  |
| 12 | infinity | -0.1 | air | stop |
| 13 | 7.044 | 3.03 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -34.597 | 1.12 | air | asphere |
| 15 | 18.735 | 0.4 | 1.90366 / 31.32 | element 8 |
| 16 | 5.134 | 2.46 | 1.51633 / 64.14 | element 9 |
| 17 | -15.611 | 0 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 35.82 | 1.14 | 1.58913 / 61.14 | element 10 |
| 20 | 6.6 | d20 | air |  |
| 21 | 11.037 | 1.75 | 1.5311 / 55.91 | element 11, asphere |
| 22 | 99.216 | d22 | air | asphere |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.04975E-04 | -1.18954E-06 | -1.41468E-08 |
| 9 | 0 | 4.56315E-05 | -1.82991E-06 | 0 |
| 13 | 0 | -2.16467E-04 | -1.72551E-06 | 2.97517E-07 |
| 14 | 0 | 3.53153E-04 | -3.59428E-06 | 5.96921E-07 |
| 21 | 0 | -3.39071E-04 | 1.03358E-06 | -6.59153E-08 |
| 22 | 0 | -5.61E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53 | mm | 0.0181 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.66 deg, position 1 | 3.58 | mm | 0.0716 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 15.58 | mm | 0.0623 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 69.68 | mm | 0.279 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 10.05 | mm | 0.0402 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 33.38 | mm | 0.134 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- The printed image height at the wide-angle end is 3.58, while the printed half angle 44.66 degrees
  traces to 3.83.
- **Doubtful value** `ih_1` (calculated 3.83012): the printed height may be that of the image
  sensor, or a rounded field angle.
