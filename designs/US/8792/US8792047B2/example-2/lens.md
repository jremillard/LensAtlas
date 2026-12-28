# Zoom lens, 13 elements, 4.42 to 125.99 mm, f/3.5 to 5.98

- lens: US8792047B2/example-2
- source: US8792047B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.42 to 125.99
- f_number: 3.5 to 5.98
- half_field_deg: 37.01 to 1.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 4.42 to 125.99
mm at f/3.5 to 5.98, with a half field of 37.01 to 1.76 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.42 | 3.5 | 37.01 | 0.78 | 29.71 | 8.9 | 2.15 | 4.7 | 7.03 |
| 2 | 15.43 | 5.1 | 14.09 | 15.73 | 10.3 | 1.1 | 8.47 | 5.47 | 10.65 |
| 3 | 125.99 | 5.98 | 1.76 | 56.38 | 0.93 | 0.51 | 10.63 | 12.64 | 6.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.721 | 1.3 | 1.8061 / 33.3 | element 1 |
| 2 | 44.521 | 4.58 | 1.497 / 81.5 | element 2 |
| 3 | -554.834 | 0.18 | air |  |
| 4 | 43.808 | 3.44 | 1.60311 / 60.6 | element 3 |
| 5 | 224.609 | d5 | air |  |
| 6 | 132.874 | 0.7 | 1.83481 / 42.7 | element 4 |
| 7 | 8.358 | 4.65 | air |  |
| 8 | -32.141 | 0.55 | 1.7725 / 49.6 | element 5 |
| 9 | 26.5 | 0.2 | air |  |
| 10 | 16.536 | 1.99 | 1.92286 / 18.9 | element 6 |
| 11 | 79.59 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.519 | 3.03 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -67.52 | 2.3 | air | asphere |
| 15 | 24.912 | 0.55 | 1.64769 / 33.8 | element 8 |
| 16 | 8.916 | 0.28 | air |  |
| 17 | 12.394 | 0.5 | 1.84666 / 23.9 | element 9 |
| 18 | 9.266 | 1.9 | 1.51633 / 64.1 | element 10 |
| 19 | -29.706 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | -39.092 | 0.7 | 1.48749 / 70.2 | element 11 |
| 22 | 12.666 | d22 | air |  |
| 23 | 17.121 | 2.88 | 1.83481 / 42.7 | element 12 |
| 24 | -22.608 | 0.45 | 1.94595 / 18 | element 13 |
| 25 | -64.627 | d25 | air |  |
| 26 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 27 | infinity | 1.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.178888 | -4.01546E-06 | 1.73083E-06 | 1.75668E-08 | 2.62605E-10 |
| 14 | -66.7199 | 1.2746E-04 | 3.44802E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42 | mm | 0.0177 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.44 | mm | 0.0338 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.01 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 15.43 | mm | 0.0617 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.06 | mm | 0.0482 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.09 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 125.99 | mm | 0.504 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.57 | mm | 0.063 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.76 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.88956): the printed height is that without distortion.
