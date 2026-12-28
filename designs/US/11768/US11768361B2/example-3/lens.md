# Zoom lens, 21 elements, 24.72 to 232.8 mm, f/4.12 to 6.41

- lens: US11768361B2/example-3
- source: US11768361B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 232.8
- f_number: 4.12 to 6.41
- half_field_deg: 37.55 to 5.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image capturing apparatus". It
has 21 elements and 2 aspheric surfaces. The focal length is 24.72 to 232.8 mm at f/4.12 to 6.41,
with a half field of 37.55 to 5.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d31 | d34 | d37 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 37.55 | 1.35 | 22.27 | 8.55 | 3.81 | 15.15 | 15.78 |
| 2 | 85 | 5.66 | 14.28 | 32.74 | 8.68 | 3.25 | 4.58 | 14.65 | 44.87 |
| 3 | 232.8 | 6.41 | 5.31 | 59.27 | 2.35 | 1 | 1.55 | 17.54 | 57.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.12 | 1.85 | 1.90366 / 31.3 | element 1 |
| 2 | 68.31 | 8.5 | 1.497 / 81.5 | element 2 |
| 3 | -753.163 | 0.15 | air |  |
| 4 | 68.747 | 6.49 | 1.618 / 63.4 | element 3 |
| 5 | 673.951 | d5 | air |  |
| 6 | 254.617 | 1.28 | 1.8515 / 40.8 | element 4 |
| 7 | 20.691 | 4.73 | air |  |
| 8 | -57.767 | 1.09 | 1.8515 / 40.8 | element 5 |
| 9 | 47.35 | 0.58 | air |  |
| 10 | 36.202 | 4.53 | 1.92286 / 20.9 | element 6 |
| 11 | -61.289 | 0.8 | air |  |
| 12 | -33.271 | 1.03 | 1.7725 / 49.6 | element 7 |
| 13 | 337.961 | d13 | air |  |
| 14 | infinity | 0.35 | air | stop |
| 15 | 27.127 | 3.03 | 1.76182 / 26.5 | element 8 |
| 16 | -1171.527 | 0.15 | air |  |
| 17 | 19.79 | 3.52 | 1.58144 / 40.8 | element 9 |
| 18 | 2966.939 | 0.82 | 2.001 / 29.1 | element 10 |
| 19 | 20.527 | 2.68 | air |  |
| 20 | 35.971 | 0.8 | 2.00069 / 25.5 | element 11 |
| 21 | 18.98 | 4.14 | 1.72 / 43.7 | element 12 |
| 22 | -63.414 | 2.19 | air |  |
| 23 | -26.193 | 0.8 | 2.001 / 29.1 | element 13 |
| 24 | -161.735 | d24 | air |  |
| 25 | 45.834 | 2.42 | 1.5311 / 55.9 | element 14, asphere |
| 26 | 249.12 | 0.9 | air | asphere |
| 27 | -168.391 | 1.25 | 1.85478 / 24.8 | element 15 |
| 28 | 173.745 | 5.51 | 1.59282 / 68.6 | element 16 |
| 29 | -26.675 | 0.15 | air |  |
| 30 | 45.614 | 6.21 | 1.497 / 81.5 | element 17 |
| 31 | -45.413 | d31 | air |  |
| 32 | 93.69 | 1.83 | 1.8 / 29.8 | element 18 |
| 33 | 332.137 | 1.1 | 1.64 / 60.1 | element 19 |
| 34 | 23.511 | d34 | air |  |
| 35 | -52.595 | 1.28 | 1.83481 / 42.7 | element 20 |
| 36 | 55.809 | 5.36 | 1.84666 / 23.9 | element 21 |
| 37 | -108.959 | d37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 25 | 0 | -3.69552E-06 | -1.82063E-07 | 1.0613E-09 | -1.28998E-11 | 3.91238E-14 |
| 26 | 0 | 2.6906E-05 | -1.86518E-07 | 9.14337E-10 | -1.126E-11 | 3.51294E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.78 | mm | 0.0631 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.55 deg, position 1 | 19 | mm | 0.38 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 85 | mm | 0.34 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.87 | mm | 0.179 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.28 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 232.8 | mm | 0.931 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.2 | mm | 0.229 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.31 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 16.946), `ih_2` (calculated 22.9949), `ih_3` (calculated
  22.9019): the printed height is that without distortion.
