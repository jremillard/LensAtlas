# Zoom lens, 11 elements, 20.92 to 39.31 mm, f/4.1

- lens: US12809138B2/example-10
- source: US12809138B2
- example: Numerical Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.92 to 39.31
- f_number: 4.1
- half_field_deg: 45.96 to 28.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus having
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 20.92 to 39.31 mm at
f/4.1, with a half field of 45.96 to 28.82 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 20.92 | 4.1 | 45.96 | 17.87 | 2.47 | 1.69 |
| 2 | 28.94 | 4.1 | 36.78 | 9.33 | 0.8 | 11.9 |
| 3 | 39.31 | 4.1 | 28.82 | 0.8 | 1.28 | 19.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.644 | 1.3 | 1.72916 / 54.7 | element 1 |
| 2 | 17.764 | 8.77 | air |  |
| 3 | -70.406 | 1.2 | 1.53775 / 74.7 | element 2 |
| 4 | 25.301 | 2.36 | air |  |
| 5 | 25.884 | 4.26 | 1.62588 / 35.7 | element 3 |
| 6 | 209.726 | d6 | air |  |
| 7 | 25.792 | 2.12 | 1.59522 / 67.7 | element 4 |
| 8 | 539.599 | 5.57 | air |  |
| 9 | infinity | 0.88 | air | stop |
| 10 | 59.108 | 1 | 1.69895 / 30.1 | element 5 |
| 11 | 19.64 | 2.76 | 1.72916 / 54.7 | element 6 |
| 12 | -88.41 | 2.69 | air |  |
| 13 | -18.122 | 1.01 | 1.54072 / 47.2 | element 7 |
| 14 | 71.719 | 2.69 | air |  |
| 15 | 23.626 | 4.9 | 1.43875 / 94.7 | element 8, asphere |
| 16 | -14.207 | d16 | air | asphere |
| 17 | 24.461 | 1 | 1.51633 / 64.1 | element 9 |
| 18 | 15.091 | 9.99 | air |  |
| 19 | -51.36 | 2 | 1.5311 / 55.9 | element 10, asphere |
| 20 | 199.736 | d20 | air | asphere |
| 21 | -991.849 | 2.03 | 2.0509 / 26.9 | element 11 |
| 22 | -167.475 | 12.67 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -2.76672E-05 | -3.81028E-08 | 1.77147E-09 |
| 16 | 0 | 8.66431E-05 | -1.50654E-07 | 3.16848E-09 |
| 19 | 0 | -2.504E-05 | -1.73349E-07 | -1.30647E-09 |
| 20 | 0 | -4.36025E-05 | -1.02183E-07 | -4.60803E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.92 | mm | 0.0837 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.67 | mm | 0.0507 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.96 deg, position 1 | 18 | mm | 0.36 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 28.94 | mm | 0.116 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.67 | mm | 0.0507 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 39.31 | mm | 0.157 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.67 | mm | 0.0507 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
