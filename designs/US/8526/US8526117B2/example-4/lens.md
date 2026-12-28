# Zoom lens, 14 elements, 5.66 to 54.22 mm, f/1.85 to 2.88

- lens: US8526117B2/example-4
- source: US8526117B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.66 to 54.22
- f_number: 1.85 to 2.88
- half_field_deg: 31.51 to 3.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 14 elements and 3 aspheric surfaces. The focal length is 5.66 to 54.22 mm at
f/1.85 to 2.88, with a half field of 31.51 to 3.66 degrees. The table gives 3 positions.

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
| 1 | 5.66 | 1.85 | 31.51 | 1.2 | 15.12 | 20.38 | 2.33 | 4.98 | 4.92 |
| 2 | 20 | 2.62 | 9.85 | 13.29 | 5.24 | 12.56 | 7.95 | 7.05 | 2.85 |
| 3 | 54.22 | 2.88 | 3.66 | 17.52 | 2.5 | 2.5 | 16.51 | 7.94 | 1.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.943 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 28.403 | 6.56 | 1.51633 / 64.1 | element 2 |
| 3 | 5458.963 | 0.15 | air |  |
| 4 | 28.888 | 6.63 | 1.804 / 46.6 | element 3 |
| 5 | 121.639 | d5 | air |  |
| 6 | 223.127 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 8.532 | 2.88 | air |  |
| 8 | 321.652 | 0.9 | 1.83481 / 42.7 | element 5 |
| 9 | 35.177 | 1.7 | air |  |
| 10 | -20.286 | 0.8 | 1.83481 / 42.7 | element 6 |
| 11 | 69.172 | 0.15 | air |  |
| 12 | 27.272 | 2.51 | 1.94595 / 18 | element 7 |
| 13 | -60.198 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 12.522 | 3.86 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -47.133 | 2.45 | air | asphere |
| 17 | 43.029 | 0.8 | 1.84666 / 23.8 | element 9 |
| 18 | 11.492 | 0.46 | air |  |
| 19 | 14.538 | 3.78 | 1.48749 / 70.2 | element 10 |
| 20 | -18.246 | d20 | air |  |
| 21 | -23.746 | 1.51 | 1.84666 / 23.8 | element 11 |
| 22 | -10.973 | 2.55 | 1.58313 / 59.4 | element 12 |
| 23 | 47.41 | d23 | air | asphere |
| 24 | 30.958 | 2.93 | 1.713 / 53.9 | element 13 |
| 25 | -11.279 | 0.8 | 1.94595 / 18 | element 14 |
| 26 | -25.336 | d26 | air |  |
| 27 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 28 | infinity | 1.98 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.319676 | -2.61669E-05 | 2.08299E-07 | 3.81647E-10 |
| 16 | 0 | 7.06333E-05 | 1.12784E-07 | 0 |
| 23 | 0 | 6.25383E-05 | -1.53421E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.66 | mm | 0.0226 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.18 | mm | 0.0327 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.51 deg, position 1 | 3.47 | mm | 0.0694 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.11 | mm | 0.0244 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.85 deg, position 2 | 3.47 | mm | 0.0694 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 54.22 | mm | 0.217 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.23 | mm | 0.0271 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.66 deg, position 3 | 3.47 | mm | 0.0694 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.30715), `ih_2` (calculated 3.54468): the printed height
  is that without distortion.
