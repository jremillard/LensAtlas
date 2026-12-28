# Zoom lens, 14 elements, 19.72 to 53.16 mm, f/4.12 to 6.07

- lens: US12399352B2/example-4
- source: US12399352B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.72 to 53.16
- f_number: 4.12 to 6.07
- half_field_deg: 48.13 to 22.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-capturing apparatus". It
has 14 elements and 3 aspheric surfaces. The focal length is 19.72 to 53.16 mm at f/4.12 to 6.07,
with a half field of 48.13 to 22.43 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d11 | d17 | d20 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 19.72 | 4.12 | 48.13 | 0.67 | 24.1 | 8.62 | 4.53 | 5.56 | 1.37 | 21.4 |
| 2 | 32.07 | 5.08 | 35.5 | 9.96 | 10.74 | 5.36 | 6.06 | 7.29 | 7.55 | 30.38 |
| 3 | 53.16 | 6.07 | 22.43 | 25.28 | 0.8 | 1.83 | 6.02 | 10.86 | 5.19 | 51.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.509 | 5.16 | 1.60311 / 60.6 | element 1 |
| 2 | 205.096 | d2 | air |  |
| 3 | 86.022 | 1.5 | 1.8515 / 40.8 | element 2 |
| 4 | 21.448 | 2.69 | air |  |
| 5 | 38.852 | 0.15 | 1.56039 / 36.6 | element 3, asphere |
| 6 | 40.313 | 1.3 | 1.7725 / 49.6 | element 4 |
| 7 | 14.601 | 7.04 | air |  |
| 8 | -57.247 | 1.2 | 1.497 / 81.6 | element 5 |
| 9 | 24.306 | 0.35 | air |  |
| 10 | 23.136 | 4.33 | 1.91082 / 35.3 | element 6 |
| 11 | 310.933 | d11 | air |  |
| 12 | 75.644 | 3.09 | 1.59282 / 68.6 | element 7 |
| 13 | -94.391 | 3.05 | air |  |
| 14 | infinity | 2.93 | air | stop |
| 15 | 73.587 | 7.1 | 1.55032 / 75.5 | element 8 |
| 16 | -13.553 | 1.3 | 1.8042 / 46.5 | element 9 |
| 17 | -26.222 | d17 | air |  |
| 18 | 62.686 | 1.5 | 1.8707 / 40.7 | element 10 |
| 19 | 17.806 | 8.9 | 1.5941 / 60.5 | element 11 |
| 20 | -37.108 | d20 | air |  |
| 21 | 349.61 | 1.2 | 1.8707 / 40.7 | element 12 |
| 22 | 32.301 | d22 | air |  |
| 23 | -797.162 | 2.5 | 1.5311 / 55.9 | element 13, asphere |
| 24 | 910.78 | d24 | air | asphere |
| 25 | 1862.912 | 5.35 | 1.51742 / 52.2 | element 14 |
| 26 | -36.134 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.78711E-06 | 1.18552E-08 | 0 | 0 |
| 23 | 0 | -6.82095E-05 | 2.64141E-07 | -1.97264E-09 | 5.95498E-12 |
| 24 | 0 | -5.99353E-05 | 2.04911E-07 | -1.2064E-09 | 2.99152E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.72 | mm | 0.0789 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 21.4 | mm | 0.0856 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.13 deg, position 1 | 18.5 | mm | 0.37 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 32.07 | mm | 0.128 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.38 | mm | 0.122 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 53.16 | mm | 0.213 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.52 | mm | 0.206 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
