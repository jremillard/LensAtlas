# Zoom lens, 13 elements, 24.72 to 101.86 mm, f/4.12 to 7.31

- lens: US11803042B2/example-3
- source: US11803042B2
- example: Numerical Example 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 101.86
- f_number: 4.12 to 7.31
- half_field_deg: 38.84 to 11.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 24.72 to 101.86 mm at f/4.12 to 7.31, with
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

| position | focal length | F-number | half field (deg) | d2 | d8 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 38.84 | 1.53 | 25.23 | 13.88 | 0.8 | 12.76 |
| 2 | 65.83 | 6.48 | 18.19 | 19.74 | 4.26 | 13.44 | 1.88 | 37.24 |
| 3 | 101.86 | 7.31 | 11.99 | 34.93 | 0.7 | 11.57 | 21.34 | 35.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.828 | 6.4 | 1.651 / 56.2 | element 1 |
| 2 | 446.648 | d2 | air |  |
| 3 | 156.813 | 1.2 | 1.95375 / 32.3 | element 2 |
| 4 | 16.504 | 8.15 | air |  |
| 5 | -64.951 | 1 | 1.70154 / 41.2 | element 3 |
| 6 | 39.312 | 0.17 | air |  |
| 7 | 29.79 | 4.9 | 1.963 / 24.1 | element 4 |
| 8 | -2376.14 | d8 | air |  |
| 9 | 35.315 | 2.3 | 2.00069 / 25.5 | element 5 |
| 10 | 1240.313 | 0.82 | air |  |
| 11 | 14.383 | 4.5 | 1.51742 / 52.4 | element 6 |
| 12 | -52.935 | 0.7 | 1.7552 / 27.5 | element 7 |
| 13 | 14.465 | 3.16 | air |  |
| 14 | infinity | 1.52 | air | stop |
| 15 | 19.259 | 0.7 | 1.91082 / 35.3 | element 8 |
| 16 | 12.159 | 4 | 1.54814 / 45.8 | element 9 |
| 17 | -54.219 | 0.8 | air |  |
| 18 | 24.276 | 1.9 | 1.59282 / 68.6 | element 10 |
| 19 | 177.532 | 2.5 | air |  |
| 20 | 60.401 | 0.7 | 1.963 / 24.1 | element 11 |
| 21 | 17.042 | d21 | air |  |
| 22 | -136.713 | 2 | 1.51823 / 58.9 | element 12, asphere |
| 23 | 201.815 | d23 | air | asphere |
| 24 | 76.787 | 3.6 | 1.94595 / 18 | element 13 |
| 25 | -897.776 | d25 | air |  |
| 26 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 27 | infinity | 1.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | -1.605E-04 | 1.12383E-06 | -3.58608E-09 | -2.1052E-11 | 9.22479E-14 |
| 23 | 0 | -1.46476E-04 | 1.04435E-06 | -5.00787E-09 | 6.37441E-12 | 2.98275E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.88 | mm | 0.0595 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.84 deg, position 1 | 19.9 | mm | 0.398 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 65.83 | mm | 0.263 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 39.36 | mm | 0.157 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.19 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 101.86 | mm | 0.407 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 37.36 | mm | 0.149 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.99 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 18.1517): the printed height is that without distortion.
