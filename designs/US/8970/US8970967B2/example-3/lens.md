# Zoom lens, 17 elements, 24.7 to 68 mm, f/3.59 to 4.12

- lens: US8970967B2/example-3
- source: US8970967B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 68
- f_number: 3.59 to 4.12
- half_field_deg: 41.22 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, image-pickup apparatus having the
same, and image projection apparatus having the same". It has 17 elements and 2 aspheric surfaces.
The focal length is 24.7 to 68 mm at f/3.59 to 4.12, with a half field of 41.22 to 17.65 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d21 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 3.59 | 41.22 | 57.94 | 1.3 | 17.8 | 2.78 | 6.98 |
| 2 | 37.28 | 3.79 | 30.13 | 27.94 | 4.97 | 15.1 | 5.58 | 14 |
| 3 | 68 | 4.12 | 17.65 | 0.36 | 16.15 | 4.88 | 12.68 | 16.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.47 | 2.5 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 31.821 | 12.85 | air |  |
| 3 | -323.099 | 2.3 | 1.7725 / 49.6 | element 2 |
| 4 | 63.648 | 0.2 | air |  |
| 5 | 54.54 | 5.54 | 1.84666 / 23.8 | element 3 |
| 6 | 143.98 | d6 | air |  |
| 7 | -797.923 | 1.9 | 1.8061 / 33.3 | element 4 |
| 8 | 59.238 | 0.1 | 1.61932 / 15.1 | element 5 |
| 9 | 47.576 | 5.99 | 1.7725 / 49.6 | element 6 |
| 10 | -126.355 | 0.15 | air |  |
| 11 | 93.158 | 2.81 | 1.83481 / 42.7 | element 7 |
| 12 | -1025.615 | 0.15 | air |  |
| 13 | 42.534 | 3.74 | 1.6968 / 55.5 | element 8 |
| 14 | 737.814 | d14 | air |  |
| 15 | infinity | 2.21 | air | stop |
| 16 | -120.919 | 1.3 | 1.883 / 40.8 | element 9 |
| 17 | 45.635 | 2.49 | air |  |
| 18 | -242.784 | 1.3 | 1.6968 / 55.5 | element 10 |
| 19 | 38.739 | 3.86 | 1.80809 / 22.8 | element 11 |
| 20 | -163.345 | 0.69 | air |  |
| 21 | infinity | d21 | air |  |
| 22 | 185.005 | 1.3 | 1.84666 / 23.8 | element 12 |
| 23 | 24.017 | 6.06 | 1.497 / 81.5 | element 13 |
| 24 | -59.008 | 0.15 | air |  |
| 25 | 32.381 | 4.83 | 1.6516 / 58.5 | element 14 |
| 26 | -109.79 | d26 | air |  |
| 27 | 3412.453 | 3.2 | 1.84666 / 23.8 | element 15 |
| 28 | -43.99 | 0.39 | air |  |
| 29 | -50.008 | 1.2 | 1.83481 / 42.7 | element 16 |
| 30 | 26.054 | d30 | air |  |
| 31 | 58.436 | 6 | 1.58313 / 59.4 | element 17 |
| 32 | -106.244 | 39.7 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.55731E-06 | 6.23483E-11 | -6.00103E-13 | 6.2275E-16 | -2.0121E-19 |
| 32 | 0 | 7.30394E-07 | -1.26882E-08 | 7.09168E-11 | -1.88617E-13 | 1.93492E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.7 | mm | 0.159 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.22 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 37.28 | mm | 0.149 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.7 | mm | 0.159 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.13 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.7 | mm | 0.159 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.65 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 21.0959): the printed height is that without distortion.
