# Zoom lens, 11 elements, 5.13 to 97.01 mm, f/3.7 to 6.92

- lens: US9372327B2/example-3
- source: US9372327B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 97.01
- f_number: 3.7 to 6.92
- half_field_deg: 33.59 to 2.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image-pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.13 to 97.01 mm at f/3.7
to 6.92, with a half field of 33.59 to 2.29 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.7 | 33.59 | 0.7 | 22.68 | 5.5 | 5.57 |
| 2 | 34.25 | 5.62 | 6.46 | 20.27 | 3.21 | 1.57 | 18.45 |
| 3 | 97.01 | 6.92 | 2.29 | 29.56 | 1.33 | 25.34 | 4.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.142 | 1 | 1.85478 / 24.8 | element 1 |
| 2 | 30.028 | 2.9 | 1.497 / 81.5 | element 2 |
| 3 | 579.637 | 0.2 | air |  |
| 4 | 29.581 | 2.2 | 1.6968 / 55.5 | element 3 |
| 5 | 116.032 | d5 | air |  |
| 6 | 152.158 | 0.65 | 1.804 / 46.6 | element 4 |
| 7 | 6.515 | 3.88 | air |  |
| 8 | -16.396 | 0.5 | 1.6968 / 55.5 | element 5 |
| 9 | 58.903 | 0.2 | air |  |
| 10 | 15.09 | 1.25 | 1.95906 / 17.5 | element 6 |
| 11 | 45.612 | d11 | air |  |
| 12 | infinity | 0.46 | air | stop |
| 13 | 6.052 | 2.2 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -18.24 | 1.16 | air | asphere |
| 15 | 14.479 | 0.7 | 1.8061 / 33.3 | element 8 |
| 16 | 4.649 | 0.42 | air |  |
| 17 | 5.639 | 1.4 | 1.497 / 81.5 | element 9 |
| 18 | 9.004 | 0.9 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 18.2 | 1.8 | 1.883 / 40.8 | element 10 |
| 21 | -32.07 | 0.5 | 1.80518 / 25.4 | element 11 |
| 22 | 62.872 | d22 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.104388 | -4.206E-04 | -2.31712E-05 | 5.05033E-07 | -5.60137E-08 |
| 14 | -6.23141 | 1.02032E-04 | -2.12332E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.23 | mm | 0.0289 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.59 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 34.25 | mm | 0.137 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 20.11 | mm | 0.0804 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.46 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 97.01 | mm | 0.388 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.02 | mm | 0.0485 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.29 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, stop.
- **Doubtful value** `ih_1` (calculated 3.01675): the printed height is that without distortion.
