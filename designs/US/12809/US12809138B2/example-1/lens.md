# Zoom lens, 12 elements, 12.42 to 29.07 mm, f/4.1 to 6.4

- lens: US12809138B2/example-1
- source: US12809138B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.42 to 29.07
- f_number: 4.1 to 6.4
- half_field_deg: 47.72 to 25.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 12.42 to 29.07 mm at
f/4.1 to 6.4, with a half field of 47.72 to 25.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 12.42 | 4.1 | 47.72 | 18.7 | 1.69 | 3.2 |
| 2 | 18.65 | 5.13 | 36.22 | 10.05 | 2.74 | 10.8 |
| 3 | 29.07 | 6.4 | 25.17 | 1.39 | 6.86 | 15.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.51 | 1 | 1.804 / 46.5 | element 1 |
| 2 | 13.253 | 5.81 | air |  |
| 3 | 384.169 | 1 | 1.59282 / 68.6 | element 2 |
| 4 | 16.237 | 2.57 | air |  |
| 5 | 20.027 | 2.35 | 1.85478 / 24.8 | element 3 |
| 6 | 43.038 | 2.86 | air |  |
| 7 | -122.389 | 1 | 1.497 / 81.5 | element 4 |
| 8 | 153.848 | d8 | air |  |
| 9 | -132.462 | 2.51 | 1.48749 / 70.2 | element 5 |
| 10 | -22.094 | 2.5 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 16.955 | 4.23 | 1.83481 / 42.7 | element 6 |
| 13 | -15.911 | 1.9 | 1.90366 / 31.3 | element 7 |
| 14 | 46.587 | 4.62 | air |  |
| 15 | 20.752 | 0.9 | 1.804 / 46.5 | element 8 |
| 16 | 8.522 | 3.98 | 1.497 / 81.5 | element 9 |
| 17 | -23.714 | d17 | air |  |
| 18 | -19.766 | 0.8 | 1.56732 / 42.8 | element 10 |
| 19 | 209.263 | 2.07 | air |  |
| 20 | -13.721 | 2 | 1.5311 / 55.9 | element 11, asphere |
| 21 | -19.057 | d21 | air | asphere |
| 22 | -129.61 | 4.47 | 1.8515 / 40.8 | element 12 |
| 23 | -26.924 | 12.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | 3.64281E-04 | 2.03779E-06 | -1.61378E-08 |
| 21 | 0 | 3.50063E-04 | 1.61923E-06 | -1.64849E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.42 | mm | 0.0497 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.29 | mm | 0.0492 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.72 deg, position 1 | 11.37 | mm | 0.227 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 18.65 | mm | 0.0746 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.29 | mm | 0.0492 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 29.07 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.29 | mm | 0.0492 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
