# Zoom lens, 13 elements, 24.72 to 101.85 mm, f/4.12 to 7.31

- lens: US11803042B2/example-2
- source: US11803042B2
- example: Numerical Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 101.85
- f_number: 4.12 to 7.31
- half_field_deg: 38.84 to 11.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 24.72 to 101.85 mm at f/4.12 to 7.31, with
a half field of 38.84 to 11.99 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d23 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 38.84 | 1.14 | 24.14 | 1.99 | 13.79 |
| 2 | 65.64 | 6.62 | 18.24 | 19.7 | 3.71 | 0.8 | 39.87 |
| 3 | 101.85 | 7.31 | 11.99 | 36.48 | 0.7 | 20.01 | 34.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.951 | 6.4 | 1.6516 / 58.5 | element 1 |
| 2 | 344.918 | d2 | air |  |
| 3 | 120.744 | 1.2 | 2.0033 / 28.3 | element 2 |
| 4 | 16.234 | 7.81 | air |  |
| 5 | -106.253 | 1 | 1.6727 / 32.1 | element 3 |
| 6 | 33.492 | 0.17 | air |  |
| 7 | 26.188 | 4.9 | 1.95906 / 17.5 | element 4 |
| 8 | 182.623 | d8 | air |  |
| 9 | 28.669 | 2.3 | 1.963 / 24.1 | element 5 |
| 10 | 278.043 | 0.82 | air |  |
| 11 | 14.524 | 4.5 | 1.58913 / 61.1 | element 6 |
| 12 | -50.234 | 0.7 | 1.78472 / 25.7 | element 7 |
| 13 | 12.756 | 3.21 | air |  |
| 14 | infinity | 2.26 | air | stop |
| 15 | 20.693 | 0.7 | 1.8515 / 40.8 | element 8 |
| 16 | 12.2 | 4 | 1.57135 / 53 | element 9 |
| 17 | -53.732 | 0.8 | air |  |
| 18 | 26.971 | 1.9 | 1.59282 / 68.6 | element 10 |
| 19 | 95.845 | 2.5 | air |  |
| 20 | 58.488 | 0.7 | 2.00069 / 25.5 | element 11 |
| 21 | 18.686 | 11.48 | air |  |
| 22 | -125.824 | 2 | 1.51823 / 58.9 | element 12, asphere |
| 23 | -800 | d23 | air | asphere |
| 24 | 68.787 | 3.6 | 1.95906 / 17.5 | element 13 |
| 25 | 1034.722 | d25 | air |  |
| 26 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 27 | infinity | 1.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | -9.99795E-05 | 1.19077E-06 | -9.43895E-09 | 5.5372E-11 | -1.53779E-13 |
| 23 | 0 | -9.15748E-05 | 9.17303E-07 | -6.57008E-09 | 3.24525E-11 | -7.51436E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.9 | mm | 0.0636 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.84 deg, position 1 | 19.9 | mm | 0.398 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 65.64 | mm | 0.263 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 41.99 | mm | 0.168 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.24 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 101.85 | mm | 0.407 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 36.8 | mm | 0.147 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.99 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 18.1557): the printed height is that without distortion.
