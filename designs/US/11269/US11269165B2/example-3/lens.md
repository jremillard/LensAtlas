# Zoom lens, 12 elements, 24.72 to 101.85 mm, f/4.29 to 7.31

- lens: US11269165B2/example-3
- source: US11269165B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 101.85
- f_number: 4.29 to 7.31
- half_field_deg: 41.8 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus having the
same". It has 12 elements and 3 aspheric surfaces. The focal length is 24.72 to 101.85 mm at f/4.29
to 7.31, with a half field of 41.8 to 11.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d17 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.29 | 41.8 | 0.7 | 24.8 | 2.5 | 19.13 | 0.8 | 13.48 |
| 2 | 67.42 | 6.16 | 17.79 | 21.58 | 3.76 | 7.72 | 13.91 | 6.53 | 31 |
| 3 | 101.85 | 7.31 | 11.8 | 33.94 | 0.8 | 7.68 | 13.95 | 20.03 | 35.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.794 | 5.12 | 1.60311 / 60.6 | element 1 |
| 2 | 540.251 | d2 | air |  |
| 3 | 94.023 | 1.15 | 1.90366 / 31.3 | element 2 |
| 4 | 15.577 | 8.2 | air |  |
| 5 | -44.302 | 0.9 | 1.48749 / 70.2 | element 3 |
| 6 | 38.054 | 1.23 | air |  |
| 7 | 29.65 | 2.91 | 1.92286 / 20.9 | element 4 |
| 8 | 90.077 | d8 | air |  |
| 9 | 19.857 | 2.71 | 1.80518 / 25.4 | element 5 |
| 10 | 1806.956 | 2.4 | air |  |
| 11 | 16.245 | 3.73 | 1.59522 / 67.7 | element 6 |
| 12 | -34.957 | 0.7 | 2.00069 / 25.5 | element 7 |
| 13 | 14.396 | 3.41 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 14.31 | 0.7 | 1.83481 / 42.7 | element 8 |
| 16 | 8.746 | 5.79 | 1.58313 / 59.4 | element 9 |
| 17 | -28.898 | d17 | air | asphere |
| 18 | 297.133 | 0.6 | 1.56384 / 60.7 | element 10 |
| 19 | 19.207 | d19 | air |  |
| 20 | -58.341 | 1.8 | 1.5311 / 55.9 | element 11, asphere |
| 21 | infinity | d21 | air | asphere |
| 22 | 111.997 | 3.77 | 1.84666 / 23.8 | element 12 |
| 23 | -140.972 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 0 | 3.30656E-05 | -2.69644E-07 | 4.13244E-09 | -2.06529E-10 | 1.91719E-12 |
| 20 | 0 | -4.65816E-05 | 5.61223E-08 | 3.33907E-09 | -3.00761E-11 | 5.7751E-14 |
| 21 | 0 | -4.90223E-05 | 1.69299E-07 | 8.90412E-10 | -1.11111E-11 | 2.20477E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.48 | mm | 0.0539 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.8 deg, position 1 | 19.9 | mm | 0.398 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 67.42 | mm | 0.27 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31 | mm | 0.124 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.79 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 101.85 | mm | 0.407 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.52 | mm | 0.142 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.8 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
