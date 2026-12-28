# Zoom lens, 12 elements, 4.1 to 64 mm, f/1.85 to 3

- lens: US7589908B2/example-7
- source: US7589908B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 64
- f_number: 1.85 to 3
- half_field_deg: 33.19 to 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.1 to 64 mm at f/1.85 to
3, with a half field of 33.19 to 2.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.1 | 1.85 | 33.19 | 0.7 | 19.8 | 0.89 | 7.57 | 3.26 |
| 2 | 15.76 | 2.7 | 9.65 | 12.89 | 4.83 | 2.96 | 2.03 | 8.8 |
| 3 | 64 | 3 | 2.4 | 20.08 | 0.71 | 2.55 | 8.98 | 1.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.284 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 20.765 | 4.6 | 1.48749 / 70.2 | element 2 |
| 3 | -832.849 | 0.18 | air |  |
| 4 | 20.562 | 3.15 | 1.6968 / 55.5 | element 3 |
| 5 | 70.585 | d5 | air |  |
| 6 | 53.905 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 5.215 | 2.4 | air |  |
| 8 | -16.257 | 0.6 | 1.713 / 53.9 | element 5 |
| 9 | 14.812 | 0.6 | air |  |
| 10 | 11.511 | 1.4 | 1.94595 / 18 | element 6 |
| 11 | 53.886 | d11 | air |  |
| 12 | 11.003 | 2.9 | 1.48749 / 70.2 | element 7, asphere |
| 13 | -23.455 | 1.3 | air | asphere |
| 14 | infinity | 2.2 | air | stop |
| 15 | 479.434 | 0.6 | 1.80518 / 25.4 | element 8 |
| 16 | 14.443 | 0.3 | air |  |
| 17 | 39.539 | 1.6 | 1.6968 / 55.5 | element 9 |
| 18 | -18.726 | d18 | air |  |
| 19 | 18.925 | 1.2 | 1.48749 / 70.2 | element 10 |
| 20 | 24.426 | d20 | air |  |
| 21 | 14.604 | 2 | 1.6968 / 55.5 | element 11 |
| 22 | -12.287 | 0.55 | 1.84666 / 23.9 | element 12 |
| 23 | -36.037 | d23 | air |  |
| 24 | infinity | 3 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -1.06924 | 1.83141E-05 | 9.64183E-07 | -1.79063E-08 |
| 13 | -1.28413 | 1.34906E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.02 | mm | 0.0241 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.19 deg, position 1 | 2.68 | mm | 0.0536 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 15.76 | mm | 0.063 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.56 | mm | 0.0462 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.65 deg, position 2 | 2.68 | mm | 0.0536 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.6 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4 deg, position 3 | 2.68 | mm | 0.0536 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.53435): the printed height is that without distortion.
