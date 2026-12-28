# Zoom lens, 10 elements, 14.4 to 29.1 mm, f/4.1 to 6.4

- lens: US12625353B2/example-6
- source: US12625353B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 29.1
- f_number: 4.1 to 6.4
- half_field_deg: 43.43 to 25.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and apparatus including the same".
It has 10 elements and 3 aspheric surfaces. The focal length is 14.4 to 29.1 mm at f/4.1 to 6.4,
with a half field of 43.43 to 25.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 14.4 | 4.1 | 43.43 | 20.42 | 1.45 | 1.75 |
| 2 | 20.26 | 5.11 | 34 | 12.64 | 1.83 | 9.14 |
| 3 | 29.1 | 6.4 | 25.11 | 4.87 | 4.99 | 13.76 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 803.531 | 1 | 1.804 / 46.5 | element 1 |
| 2 | 9.701 | 3.98 | air | asphere |
| 3 | 15.152 | 2.72 | 1.85478 / 24.8 | element 2 |
| 4 | 26.245 | d4 | air |  |
| 5 | 127.703 | 1.7 | 1.6516 / 58.5 | element 3 |
| 6 | -66.256 | 4.27 | air |  |
| 7 | 33.71 | 3.14 | 1.72 / 42 | element 4 |
| 8 | -10.341 | 1.01 | 1.8061 / 33.3 | element 5 |
| 9 | -62.644 | 2.03 | air |  |
| 10 | infinity | 4.41 | air | stop |
| 11 | 23.914 | 1.5 | 1.83481 / 42.7 | element 6 |
| 12 | 10.631 | 4.44 | 1.497 / 81.5 | element 7 |
| 13 | -21.854 | d13 | air |  |
| 14 | 13.78 | 0.8 | 1.85478 / 24.8 | element 8 |
| 15 | 10.678 | 4.14 | air |  |
| 16 | -9.868 | 2 | 1.5311 / 55.9 | element 9, asphere |
| 17 | -13.822 | d17 | air | asphere |
| 18 | -26.595 | 2 | 1.90366 / 31.3 | element 10 |
| 19 | -19.72 | 16.22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.986026 | 8.02238E-05 | 1.02101E-07 | 1.2611E-09 |
| 16 | 0 | 1.91375E-04 | 4.24667E-06 | -7.26056E-08 |
| 17 | 0 | 1.29126E-04 | 2.06861E-06 | -4.10995E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.22 | mm | 0.0649 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.43 deg, position 1 | 11.42 | mm | 0.228 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 20.26 | mm | 0.081 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.22 | mm | 0.0649 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 34.0 deg, position 2 | 12.56 | mm | 0.251 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.22 | mm | 0.0649 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 25.11 deg, position 3 | 13.22 | mm | 0.264 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
