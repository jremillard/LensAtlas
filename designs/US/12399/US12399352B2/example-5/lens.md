# Zoom lens, 14 elements, 18.5 to 58.92 mm, f/4.12 to 6.48

- lens: US12399352B2/example-5
- source: US12399352B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 58.92
- f_number: 4.12 to 6.48
- half_field_deg: 49.09 to 19.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-capturing apparatus". It
has 14 elements and 2 aspheric surfaces. The focal length is 18.5 to 58.92 mm at f/4.12 to 6.48,
with a half field of 49.09 to 19.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d20 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 4.12 | 49.09 | 0.52 | 35.49 | 3.04 | 4.99 | 2.4 | 24.47 |
| 2 | 35.02 | 5.39 | 31.79 | 11.91 | 13.46 | 2.21 | 5.82 | 20.7 | 23.18 |
| 3 | 58.92 | 6.48 | 19.95 | 26.34 | 1.34 | 0.6 | 7.42 | 26.66 | 37.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.063 | 1.5 | 1.7783 / 23.9 | element 1 |
| 2 | 56.087 | 5.67 | 1.72916 / 54.7 | element 2 |
| 3 | 207.626 | d3 | air |  |
| 4 | 166.987 | 1.5 | 1.8707 / 40.7 | element 3 |
| 5 | 19.406 | 6.48 | air |  |
| 6 | 93.194 | 1.3 | 1.755 / 52.3 | element 4 |
| 7 | 24.593 | 7.15 | air |  |
| 8 | -38.893 | 1.2 | 1.497 / 81.6 | element 5 |
| 9 | 72.839 | 0.25 | air |  |
| 10 | 44.017 | 6.04 | 1.8919 / 37.1 | element 6 |
| 11 | -67.133 | d11 | air |  |
| 12 | -479.567 | 2.43 | 1.59282 / 68.6 | element 7 |
| 13 | -50.771 | 2.66 | air |  |
| 14 | infinity | 0.9 | air | stop |
| 15 | 26.572 | 4.02 | 1.55032 / 75.5 | element 8 |
| 16 | -18.947 | 1 | 1.755 / 52.3 | element 9 |
| 17 | -104.111 | 5.33 | air |  |
| 18 | 34.297 | 1 | 1.8707 / 40.7 | element 10 |
| 19 | 13.696 | 4.83 | 1.5941 / 60.5 | element 11 |
| 20 | -45.111 | d20 | air |  |
| 21 | 41.785 | 1.2 | 1.8707 / 40.7 | element 12 |
| 22 | 17.825 | d22 | air |  |
| 23 | -51.718 | 2.5 | 1.5311 / 55.9 | element 13, asphere |
| 24 | -44.013 | d24 | air | asphere |
| 25 | -48.971 | 4.14 | 1.51742 / 52.2 | element 14 |
| 26 | -30.063 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 7.20389E-06 | 6.1251E-07 | -8.74905E-09 | 4.44564E-11 |
| 24 | 0 | 1.20516E-05 | 3.59941E-07 | -4.10774E-09 | 1.22521E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 24.47 | mm | 0.0979 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.09 deg, position 1 | 18.5 | mm | 0.37 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 35.02 | mm | 0.14 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.18 | mm | 0.0927 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 58.92 | mm | 0.236 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.26 | mm | 0.149 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
