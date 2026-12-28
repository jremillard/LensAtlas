# Zoom lens, 14 elements, 3.86 to 36.97 mm, f/1.85 to 3.9

- lens: US8526117B2/example-6
- source: US8526117B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.86 to 36.97
- f_number: 1.85 to 3.9
- half_field_deg: 41.97 to 5.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 14 elements and 3 aspheric surfaces. The focal length is 3.86 to 36.97 mm at
f/1.85 to 3.9, with a half field of 41.97 to 5.37 degrees. The table gives 3 positions.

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
| 1 | 3.86 | 1.85 | 41.97 | 1 | 15.48 | 25.39 | 2.3 | 8.25 | 3.96 |
| 2 | 10.09 | 3.37 | 18.99 | 13.34 | 5.34 | 19.54 | 5.95 | 10.09 | 2.12 |
| 3 | 36.97 | 3.9 | 5.37 | 17.68 | 2.5 | 2.5 | 21.49 | 10.27 | 1.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.778 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 33.445 | 7.25 | 1.51633 / 64.1 | element 2 |
| 3 | 364.781 | 0.15 | air |  |
| 4 | 27.177 | 4.52 | 1.804 / 46.6 | element 3 |
| 5 | 75.983 | d5 | air |  |
| 6 | 40.721 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 7.468 | 4.19 | air |  |
| 8 | -84.784 | 0.9 | 1.83481 / 42.7 | element 5 |
| 9 | 30.882 | 1.72 | air |  |
| 10 | -21.404 | 0.8 | 1.83481 / 42.7 | element 6 |
| 11 | 47.855 | 0.15 | air |  |
| 12 | 25.992 | 2.44 | 1.94595 / 18 | element 7 |
| 13 | -59.415 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 14.11 | 4.18 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -27.514 | 2.25 | air | asphere |
| 17 | 63.696 | 0.8 | 1.84666 / 23.8 | element 9 |
| 18 | 13.233 | 0.44 | air |  |
| 19 | 15.794 | 4.37 | 1.48749 / 70.2 | element 10 |
| 20 | -14.87 | d20 | air |  |
| 21 | -25.983 | 1.1 | 1.84666 / 23.8 | element 11 |
| 22 | -11.548 | 0.7 | 1.58313 / 59.4 | element 12 |
| 23 | 13.43 | d23 | air | asphere |
| 24 | 15.449 | 3.49 | 1.713 / 53.9 | element 13 |
| 25 | -10.281 | 0.8 | 1.94595 / 18 | element 14 |
| 26 | -23.843 | d26 | air |  |
| 27 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 28 | infinity | 1.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.400925 | -3.30097E-05 | 3.5985E-07 | -3.12207E-10 |
| 16 | 0 | 1.01427E-04 | 2.01032E-07 | 0 |
| 23 | 0 | 5.1038E-05 | -3.13574E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.86 | mm | 0.0154 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.21 | mm | 0.0288 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.97 deg, position 1 | 3.47 | mm | 0.0694 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 10.09 | mm | 0.0404 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.37 | mm | 0.0215 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.99 deg, position 2 | 3.47 | mm | 0.0694 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 36.97 | mm | 0.148 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.19 | mm | 0.0208 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.37 deg, position 3 | 3.47 | mm | 0.0694 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.3381): the printed height is that without distortion.
