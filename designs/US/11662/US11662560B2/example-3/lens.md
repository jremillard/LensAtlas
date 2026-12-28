# Zoom lens, 7 elements, 20.01 to 43.64 mm, f/4.6 to 6.5

- lens: US11662560B2/example-3
- source: US11662560B2
- example: Numerical Example 3, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.01 to 43.64
- f_number: 4.6 to 6.5
- half_field_deg: 31.79 to 17.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
7 elements and 4 aspheric surfaces. The focal length is 20.01 to 43.64 mm at f/4.6 to 6.5, with a
half field of 31.79 to 17.38 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 20.01 | 4.6 | 31.79 | 30.36 | 1.63 | 4.57 | 32.94 |
| 2 | 28 | 5.23 | 26.01 | 15.77 | 1.73 | 4.46 | 38.93 |
| 3 | 43.64 | 6.5 | 17.38 | 2.7 | 1.94 | 4.26 | 50.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.041 | 1 | 1.6779 / 55.3 | element 1 |
| 2 | 14.587 | 6.28 | air |  |
| 3 | -123.45 | 1.7 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 83.324 | 0.4 | air | asphere |
| 5 | 22.516 | 1.98 | 2.00069 / 25.5 | element 3 |
| 6 | 30.884 | d6 | air |  |
| 7 | 111.17 | 1.73 | 1.72916 / 54.7 | element 4 |
| 8 | -49.476 | 1 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 15.304 | 2.5 | 1.72916 / 54.7 | element 5 |
| 11 | 55.762 | d11 | air |  |
| 12 | -414.445 | 0.7 | 1.85478 / 24.8 | element 6 |
| 13 | 21.52 | d13 | air |  |
| 14 | -24.745 | 2.37 | 1.5439 / 56.1 | element 7, asphere |
| 15 | -13.273 | d15 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.06687E-05 | -2.4019E-07 | 2.29892E-09 | -6.11185E-12 |
| 4 | 0 | -9.59718E-06 | -2.74436E-07 | 2.73461E-09 | -7.90906E-12 |
| 14 | 0 | -1.65669E-04 | -5.36961E-07 | -3.86282E-08 | 9.59619E-10 |
| 15 | 0 | -7.58667E-05 | -5.73278E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.01 | mm | 0.08 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 32.94 | mm | 0.132 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.79 deg, position 1 | 12.4 | mm | 0.248 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.93 | mm | 0.156 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.01 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 43.64 | mm | 0.175 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.55 | mm | 0.202 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.38 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 11.2255), `ih_2` (calculated 13.0858): the printed height
  is that without distortion.
