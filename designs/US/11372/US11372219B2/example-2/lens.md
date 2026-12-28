# Zoom lens, 17 elements, 8 to 16 mm, f/4.12

- lens: US11372219B2/example-2
- source: US11372219B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 16
- f_number: 4.12
- half_field_deg: 69.7 to 53.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 17 elements and 4 aspheric surfaces. The focal length is 8 to 16 mm at f/4.12,
with a half field of 69.7 to 53.52 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d12 | d13 | d19 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 4.12 | 69.7 | 24.41 | 1.52 | 2.31 | 3.49 |
| 2 | 14.67 | 4.12 | 55.87 | 4.57 | 1.34 | 2.48 | 16.74 |
| 3 | 16 | 4.12 | 53.52 | 2.62 | 1.27 | 2.55 | 19.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.891 | 2.9 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 21.099 | 11.54 | air | asphere |
| 3 | 47.796 | 2.3 | 1.43875 / 94.7 | element 2 |
| 4 | 25.806 | 5.18 | air |  |
| 5 | 27.639 | 2.1 | 2.00069 / 25.5 | element 3, asphere |
| 6 | 19.073 | 7.22 | air |  |
| 7 | 78.241 | 1.3 | 2.0509 / 26.9 | element 4 |
| 8 | 21.05 | 6.98 | air |  |
| 9 | -42.212 | 1.15 | 1.59522 / 67.7 | element 5 |
| 10 | 97.173 | 0.15 | air |  |
| 11 | 40.667 | 6.91 | 1.85478 / 24.8 | element 6 |
| 12 | -56.23 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 28.464 | 0.65 | 1.95906 / 17.5 | element 7 |
| 15 | 11.436 | 4.8 | 1.85025 / 30.1 | element 8 |
| 16 | -350.486 | 0.62 | air |  |
| 17 | -37.382 | 0.65 | 1.883 / 40.8 | element 9 |
| 18 | 14.136 | 4.39 | 1.92286 / 20.9 | element 10 |
| 19 | -134.377 | d19 | air |  |
| 20 | 13.687 | 0.95 | 2.0509 / 26.9 | element 11 |
| 21 | 10.662 | 6.39 | 1.497 / 81.5 | element 12 |
| 22 | -51.948 | 0.15 | air |  |
| 23 | 16.159 | 0.95 | 2.0509 / 26.9 | element 13 |
| 24 | 9.292 | 9.56 | 1.497 / 81.5 | element 14 |
| 25 | -36.546 | 0.92 | air |  |
| 26 | -19.039 | 1.2 | 1.90043 / 37.4 | element 15 |
| 27 | 20.738 | 7.01 | 1.497 / 81.5 | element 16 |
| 28 | -30.499 | d28 | air | asphere |
| 29 | -85.83 | 5.19 | 1.804 / 46.6 | element 17 |
| 30 | -34.699 | 10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.53571E-06 | -5.06204E-09 | 4.88628E-12 | -1.853E-15 | 2.73266E-20 | 2.02336E-22 |
| 2 | -0.670065 | 5.33306E-07 | -7.83132E-09 | 3.85625E-13 | -7.53499E-15 | 8.79029E-18 | -3.67394E-21 |
| 5 | 0 | -1.36163E-05 | 8.77109E-09 | -1.12972E-10 | 2.77577E-13 | -2.79925E-16 | 7.55759E-20 |
| 28 | 0 | 4.97175E-05 | 9.95061E-08 | 6.20192E-10 | -2.21474E-11 | 1.43368E-13 | -3.74149E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 69.7 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 14.67 | mm | 0.0587 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 55.87 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 53.52 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 22.2839), `ih_3` (calculated 22.1438): the printed height
  is that without distortion.
