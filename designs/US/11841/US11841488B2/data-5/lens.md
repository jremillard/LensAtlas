# Zoom lens, 21 elements, 24.72 to 200 mm, f/4.12 to 6.41

- lens: US11841488B2/data-5
- source: US11841488B2
- example: Numerical Data 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 200
- f_number: 4.12 to 6.41
- half_field_deg: 37.55 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 21 elements and 2 aspheric surfaces. The focal length is 24.72 to 200 mm
at f/4.12 to 6.41, with a half field of 37.55 to 6.17 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d37 |
|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 37.55 | 1.32 | 21.97 | 8.45 | 14.51 |
| 2 | 70.54 | 5.66 | 17.05 | 27.03 | 10.37 | 3.2 | 41.28 |
| 3 | 200 | 6.41 | 6.17 | 53.37 | 2.35 | 1 | 57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.412 | 1.85 | 1.90366 / 31.3 | element 1 |
| 2 | 66.203 | 8.65 | 1.497 / 81.5 | element 2 |
| 3 | -901.353 | 0.15 | air |  |
| 4 | 67.844 | 6.55 | 1.618 / 63.3 | element 3 |
| 5 | 636.631 | d5 | air |  |
| 6 | 248.838 | 1.28 | 1.8515 / 40.8 | element 4 |
| 7 | 19.861 | 4.86 | air |  |
| 8 | -55.253 | 1.09 | 1.8515 / 40.8 | element 5 |
| 9 | 47.17 | 0.61 | air |  |
| 10 | 34.885 | 4.19 | 1.92286 / 20.9 | element 6 |
| 11 | -66.547 | 0.93 | air |  |
| 12 | -30.461 | 1.03 | 1.7725 / 49.6 | element 7 |
| 13 | 672.724 | d13 | air |  |
| 14 | infinity | 0.35 | air | stop |
| 15 | 31.737 | 2.87 | 1.76182 / 26.5 | element 8 |
| 16 | -168.821 | 0.15 | air |  |
| 17 | 19.509 | 3.28 | 1.56732 / 42.8 | element 9 |
| 18 | 309.261 | 0.82 | 2.001 / 29.1 | element 10 |
| 19 | 22.249 | 2.53 | air |  |
| 20 | 34.965 | 0.8 | 2.00069 / 25.5 | element 11 |
| 21 | 18.128 | 5.07 | 1.72 / 43.7 | element 12 |
| 22 | -63.323 | 2.25 | air |  |
| 23 | -26.498 | 0.8 | 2.001 / 29.1 | element 13 |
| 24 | -111.847 | d24 | air |  |
| 25 | 57.849 | 1.82 | 1.5311 / 55.9 | element 14, asphere |
| 26 | 91.586 | 2.04 | air | asphere |
| 27 | -134.898 | 1.25 | 1.85478 / 24.8 | element 15 |
| 28 | 177.492 | 4.98 | 1.59282 / 68.6 | element 16 |
| 29 | -29.167 | 0.15 | air |  |
| 30 | 45.03 | 5.73 | 1.497 / 81.5 | element 17 |
| 31 | -37.22 | 3.73 | air |  |
| 32 | 78.768 | 1.73 | 1.80518 / 25.4 | element 18 |
| 33 | 190.055 | 1.1 | 1.61772 / 49.8 | element 19 |
| 34 | 24.341 | 15.54 | air |  |
| 35 | -50.217 | 1.28 | 1.83481 / 42.7 | element 20 |
| 36 | 46.993 | 6.31 | 1.84666 / 23.8 | element 21 |
| 37 | -110.119 | d37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 25 | 0 | 3.84212E-06 | 1.7259E-07 | -8.11091E-09 | 9.58508E-11 | -4.31421E-13 |
| 26 | 0 | 3.30206E-05 | 1.41088E-07 | -7.15728E-09 | 7.8818E-11 | -3.28895E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.51 | mm | 0.058 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.55 deg, position 1 | 19 | mm | 0.38 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 70.54 | mm | 0.282 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.28 | mm | 0.165 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.05 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 200 | mm | 0.8 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57 | mm | 0.228 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.17 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.9592), `ih_2` (calculated 22.9878), `ih_3` (calculated
  22.8767): the printed height is that without distortion.
