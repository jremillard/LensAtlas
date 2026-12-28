# Zoom lens, 18 elements, 72.1 to 194 mm, f/2.89 to 2.91

- lens: US12259534B2/example-3
- source: US12259534B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 194
- f_number: 2.89 to 2.91
- half_field_deg: 16.7 to 6.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and optical apparatus". It has 18
elements and 2 aspheric surfaces. The focal length is 72.1 to 194 mm at f/2.89 to 2.91, with a half
field of 16.7 to 6.36 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d17 | d25 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 2.89 | 16.7 | 1 | 11.47 | 12.05 | 12.17 | 14.88 | 16.67 | 14.23 |
| 2 | 135 | 2.89 | 9.1 | 45.78 | 8.33 | 18.97 | 5.26 | 7.07 | 17.84 | 24.02 |
| 3 | 194 | 2.91 | 6.36 | 62.02 | 3.88 | 23.08 | 1.14 | 1.1 | 22.76 | 29.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.053 | 7.52 | 1.497 / 81.5 | element 1 |
| 2 | 725.524 | 0.2 | air |  |
| 3 | 112.009 | 1.8 | 1.6134 / 44.3 | element 2 |
| 4 | 52.969 | 12.5 | 1.43875 / 94.7 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | infinity | 1.08 | air |  |
| 7 | -2555.714 | 1.4 | 1.59282 / 68.6 | element 4 |
| 8 | 68.931 | 4.02 | air |  |
| 9 | -82.201 | 1.3 | 1.76385 / 48.5 | element 5 |
| 10 | 48.635 | 4.99 | 1.85478 / 24.8 | element 6 |
| 11 | 406.572 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 55.885 | 6.56 | 1.497 / 81.5 | element 7, asphere |
| 14 | -109.609 | d14 | air |  |
| 15 | -36.129 | 1 | 1.60342 / 38 | element 8 |
| 16 | 63.489 | 4.84 | 1.738 / 32.3 | element 9 |
| 17 | -77.556 | d17 | air |  |
| 18 | 179.554 | 1 | 2.0509 / 26.9 | element 10 |
| 19 | 54.696 | 6.07 | 1.497 / 81.5 | element 11 |
| 20 | -65.807 | 0.15 | air |  |
| 21 | 102.171 | 5.62 | 1.497 / 81.5 | element 12 |
| 22 | -55.362 | 1 | 2.0509 / 26.9 | element 13 |
| 23 | -87.7 | 0.15 | air |  |
| 24 | 57.524 | 4.17 | 1.883 / 40.8 | element 14 |
| 25 | 554.215 | d25 | air |  |
| 26 | 144.214 | 2.88 | 1.66565 / 35.6 | element 15 |
| 27 | -251.12 | 1 | 1.6968 / 55.5 | element 16 |
| 28 | 28.677 | d28 | air |  |
| 29 | -445.944 | 6.31 | 1.85478 / 24.8 | element 17 |
| 30 | -41.161 | 3.64 | air |  |
| 31 | -22.92 | 1.9 | 1.801 / 35 | element 18, asphere |
| 32 | -70.502 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -8.76146E-07 | 5.67123E-10 | 1.84872E-13 | 0 | 0 |
| 31 | 0 | 1.18552E-05 | 1.25785E-08 | 3.61618E-12 | 1.46291E-14 | 7.879E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.7 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.1 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.36 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
