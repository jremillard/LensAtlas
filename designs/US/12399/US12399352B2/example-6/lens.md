# Zoom lens, 14 elements, 20.6 to 58.91 mm, f/4.12 to 6.31

- lens: US12399352B2/example-6
- source: US12399352B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 58.91
- f_number: 4.12 to 6.31
- half_field_deg: 45.9 to 20.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-capturing apparatus". It
has 14 elements and 2 aspheric surfaces. The focal length is 20.6 to 58.91 mm at f/4.12 to 6.31,
with a half field of 45.9 to 20.22 degrees. The table gives 3 positions.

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
| 1 | 20.6 | 4.12 | 45.9 | 0.69 | 33.23 | 3.91 | 4.71 | 6.84 | 27.1 |
| 2 | 35.03 | 5.2 | 32.29 | 10.05 | 14.33 | 2.99 | 5.64 | 22.21 | 27.92 |
| 3 | 58.91 | 6.31 | 20.22 | 23.93 | 1.58 | 0.58 | 8.05 | 28.13 | 45.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.873 | 1.5 | 1.76182 / 26.5 | element 1 |
| 2 | 51.326 | 5.35 | 1.71999 / 50.2 | element 2 |
| 3 | 161.429 | d3 | air |  |
| 4 | 129.661 | 1.5 | 1.8707 / 40.7 | element 3 |
| 5 | 18.545 | 6.19 | air |  |
| 6 | 91.584 | 1.3 | 1.755 / 52.3 | element 4 |
| 7 | 24.609 | 6.73 | air |  |
| 8 | -36.819 | 1.2 | 1.497 / 81.5 | element 5 |
| 9 | 82.954 | 0.25 | air |  |
| 10 | 43.868 | 5.83 | 1.8919 / 37.1 | element 6 |
| 11 | -66.028 | d11 | air |  |
| 12 | -562.956 | 3 | 1.59282 / 68.6 | element 7 |
| 13 | -53.369 | 4.84 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 32.842 | 3.45 | 1.55032 / 75.5 | element 8 |
| 16 | -18.593 | 1 | 1.755 / 52.3 | element 9 |
| 17 | -114.029 | 4.2 | air |  |
| 18 | 36.476 | 1 | 1.8707 / 40.7 | element 10 |
| 19 | 15.972 | 5.33 | 1.5941 / 60.5 | element 11 |
| 20 | -43.901 | d20 | air |  |
| 21 | 45.177 | 1.2 | 1.8707 / 40.7 | element 12 |
| 22 | 19.683 | d22 | air |  |
| 23 | -50.553 | 2.5 | 1.5311 / 55.9 | element 13, asphere |
| 24 | -38.515 | d24 | air | asphere |
| 25 | -52.948 | 4.01 | 1.51742 / 52.2 | element 14 |
| 26 | -32.289 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 2.34212E-05 | 2.65808E-07 | -1.22942E-10 | -1.2794E-11 |
| 24 | 0 | 2.47727E-05 | 1.23081E-07 | 1.2419E-09 | -1.64146E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 27.1 | mm | 0.108 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.9 deg, position 1 | 18.8 | mm | 0.376 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 35.03 | mm | 0.14 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.92 | mm | 0.112 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 58.91 | mm | 0.236 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.41 | mm | 0.182 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
