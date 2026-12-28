# Zoom lens, 13 elements, 24.72 to 101.85 mm, f/4.11 to 7.31

- lens: US11803042B2/example-1
- source: US11803042B2
- example: Numerical Example 1, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 101.85
- f_number: 4.11 to 7.31
- half_field_deg: 38.84 to 11.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 24.72 to 101.85 mm at f/4.11 to 7.31, with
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

| position | focal length | F-number | half field (deg) | d2 | d8 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.11 | 38.84 | 1.44 | 24.94 | 2.5 | 15.04 | 1.16 | 11.12 |
| 2 | 66.67 | 6.18 | 17.98 | 19.55 | 4.11 | 3.87 | 13.66 | 2.75 | 34.65 |
| 3 | 101.85 | 7.31 | 11.99 | 32.15 | 0.7 | 4.03 | 13.5 | 19.87 | 35.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.962 | 6.4 | 1.60311 / 60.6 | element 1 |
| 2 | 421.715 | d2 | air |  |
| 3 | 142.374 | 1.2 | 1.90366 / 31.3 | element 2 |
| 4 | 15.994 | 8.29 | air |  |
| 5 | -85.062 | 1 | 1.60311 / 60.6 | element 3 |
| 6 | 30.559 | 0.17 | air |  |
| 7 | 24.88 | 4.9 | 1.84666 / 23.9 | element 4 |
| 8 | 162.207 | d8 | air |  |
| 9 | 25.551 | 2.3 | 1.90366 / 31.3 | element 5 |
| 10 | infinity | 0.82 | air |  |
| 11 | 16.661 | 4.5 | 1.60311 / 60.6 | element 6 |
| 12 | -40.41 | 0.7 | 1.90366 / 31.3 | element 7 |
| 13 | 14.796 | 3.21 | air |  |
| 14 | infinity | 1.82 | air | stop |
| 15 | 23.294 | 0.7 | 1.91082 / 35.3 | element 8 |
| 16 | 13.732 | 4 | 1.60311 / 60.6 | element 9 |
| 17 | -56.31 | 0.8 | air |  |
| 18 | 30.833 | 1.9 | 1.60311 / 60.6 | element 10 |
| 19 | infinity | d19 | air |  |
| 20 | 42.206 | 0.7 | 1.91082 / 35.3 | element 11 |
| 21 | 16.989 | d21 | air |  |
| 22 | -51.498 | 2 | 1.5311 / 55.9 | element 12, asphere |
| 23 | -800 | d23 | air | asphere |
| 24 | 144.43 | 3.6 | 1.84666 / 23.9 | element 13 |
| 25 | -116.569 | d25 | air |  |
| 26 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 27 | infinity | 1.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | -1.57463E-04 | 1.04871E-06 | -1.26019E-09 | -4.88195E-11 | 2.09933E-13 |
| 23 | 0 | -1.4514E-04 | 1.09597E-06 | -5.39275E-09 | 6.43335E-12 | 1.24146E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 13.24 | mm | 0.053 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.84 deg, position 1 | 19.9 | mm | 0.398 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 66.67 | mm | 0.267 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 36.77 | mm | 0.147 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.98 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 101.85 | mm | 0.407 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 37.68 | mm | 0.151 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.99 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 18.0964): the printed height is that without distortion.
