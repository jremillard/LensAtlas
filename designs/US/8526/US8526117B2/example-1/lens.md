# Zoom lens, 14 elements, 5.01 to 47.93 mm, f/1.85 to 2.88

- lens: US8526117B2/example-1
- source: US8526117B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.01 to 47.93
- f_number: 1.85 to 2.88
- half_field_deg: 34.72 to 4.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 14 elements and 3 aspheric surfaces. The focal length is 5.01 to 47.93 mm at
f/1.85 to 2.88, with a half field of 34.72 to 4.14 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.01 | 1.85 | 34.72 | 1.02 | 19.18 | 14.49 | 2.3 | 4.2 | 4.92 |
| 2 | 25.3 | 2.62 | 7.82 | 16.1 | 6.4 | 4.77 | 9.72 | 7.24 | 1.89 |
| 3 | 47.93 | 2.88 | 4.14 | 21.4 | 2.68 | 2.35 | 10.57 | 6.44 | 2.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.977 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 26.388 | 5.64 | 1.51633 / 64.1 | element 2 |
| 3 | 574.024 | 0.15 | air |  |
| 4 | 27.403 | 3.42 | 1.804 / 46.6 | element 3 |
| 5 | 107.773 | d5 | air |  |
| 6 | 76.775 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 7.936 | 3.07 | air |  |
| 8 | 185.26 | 0.9 | 1.83481 / 42.7 | element 5 |
| 9 | 21.631 | 1.92 | air |  |
| 10 | -19.663 | 0.8 | 1.83481 / 42.7 | element 6 |
| 11 | -347.805 | 0.15 | air |  |
| 12 | 28.445 | 2.36 | 1.94595 / 18 | element 7 |
| 13 | -65.38 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 12.632 | 4.02 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -45.714 | 3.18 | air | asphere |
| 17 | 27.376 | 0.8 | 1.84666 / 23.8 | element 9 |
| 18 | 9.481 | 0.68 | air |  |
| 19 | 10.918 | 3.74 | 1.48749 / 70.2 | element 10 |
| 20 | -16.949 | d20 | air |  |
| 21 | -22.202 | 1.2 | 1.84666 / 23.8 | element 11 |
| 22 | -10.504 | 0.7 | 1.58313 / 59.4 | element 12 |
| 23 | 17.241 | d23 | air | asphere |
| 24 | 18.707 | 3.25 | 1.713 / 53.9 | element 13 |
| 25 | -11.247 | 0.8 | 1.94595 / 18 | element 14 |
| 26 | -24.849 | d26 | air |  |
| 27 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 28 | infinity | 1.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.0181913 | -2.86139E-05 | 3.12186E-07 | 1.15908E-09 |
| 16 | 0 | 9.85637E-05 | 3.76346E-07 | 0 |
| 23 | 0 | 5.53659E-05 | -1.69511E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.01 | mm | 0.02 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.72 deg, position 1 | 3.47 | mm | 0.0694 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.19 | mm | 0.0328 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 25.3 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.82 deg, position 2 | 3.47 | mm | 0.0694 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 47.93 | mm | 0.192 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.14 deg, position 3 | 3.47 | mm | 0.0694 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
- **Doubtful value** `ih_1` (calculated 3.31333): the printed height is that without distortion.
