# Zoom lens, 13 elements, 6.48 to 8.68 mm, f/3.48 to 4.06

- lens: US8649105B2/example-2
- source: US8649105B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.48 to 8.68
- f_number: 3.48 to 4.06
- half_field_deg: 29.07 to 24.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 6.48 to 8.68 mm
at f/3.48 to 4.06, with a half field of 29.07 to 24.05 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.48 | 3.48 | 29.07 | 0.75 | 10.82 | 13.46 | 2.52 | 7.59 | 8.8 |
| 2 | 21.19 | 4.99 | 10.36 | 7.57 | 5.34 | 2.63 | 13.34 | 5.77 | 10.63 |
| 3 | 61.49 | 5.74 | 3.61 | 15.31 | 0.79 | 0.44 | 15.54 | 10.16 | 6.24 |
| 4 | 55.37 | 5.51 | 4 | 14.87 | 1.04 | 0.43 | 15.55 | 8.26 | 8.14 |
| 5 | 8.68 | 4.06 | 24.05 | 1.54 | 9.79 | 10.33 | 5.65 | 9.57 | 6.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.973 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 21.912 | 3.75 | 1.48749 / 70.2 | element 2 |
| 3 | 50000 | 0.1 | air |  |
| 4 | 21.042 | 2.3 | 1.6968 / 55.5 | element 3 |
| 5 | 97.541 | d5 | air |  |
| 6 | 569.747 | 1.05 | 1.85135 / 40.1 | element 4 |
| 7 | 7.49 | 3.88 | air | asphere |
| 8 | -15.594 | 0.6 | 1.713 / 53.9 | element 5 |
| 9 | 39.087 | 0.1 | air |  |
| 10 | 20.359 | 1.85 | 1.94595 / 18 | element 6 |
| 11 | -86.093 | d11 | air |  |
| 12 | infinity | 8.5 | 1.834 / 37.2 |  |
| 13 | infinity | 1.4 | air |  |
| 14 | -11.967 | 0.6 | 1.51633 / 64.1 | element 7 |
| 15 | -18.11 | d15 | air |  |
| 16 | 9.944 | 2.5 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -36.069 | 1.5 | air | asphere |
| 18 | infinity | 1 | air | stop |
| 19 | 12.222 | 0.6 | 1.84666 / 23.9 | element 9 |
| 20 | 7.719 | 1.3 | air |  |
| 21 | 18.265 | 2.1 | 1.48749 / 70.2 | element 10 |
| 22 | -12.411 | 0.6 | 1.7725 / 49.6 | element 11 |
| 23 | -25.912 | 0.3 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | -32.69 | 0.7 | 1.48749 / 70.2 | element 12 |
| 26 | 32.69 | d26 | air |  |
| 27 | 16.906 | 2 | 1.48749 / 70.2 | element 13 |
| 28 | -38.134 | d28 | air |  |
| 29 | infinity | 1 | 1.51633 / 64.1 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.128711 | -1.40311E-05 | -4.83079E-07 | 0 |
| 16 | -0.609172 | -3.96922E-05 | 2.92135E-08 | -1.13412E-09 |
| 17 | -0.689933 | 2.56587E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.48 | mm | 0.0259 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.46 | mm | 0.0418 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.07 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 21.19 | mm | 0.0848 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.29 | mm | 0.0492 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.36 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 61.49 | mm | 0.246 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.61 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 55.37 | mm | 0.221 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 9.8 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 4.0 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 8.68 | mm | 0.0347 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 8.49 | mm | 0.034 | printed | TABLE-US-00002 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 24.05 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.3424), `ih_5` (calculated 3.70981): the printed height is
  that without distortion.
