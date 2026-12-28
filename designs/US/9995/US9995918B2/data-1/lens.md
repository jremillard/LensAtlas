# Zoom lens, 14 elements, 56.8 to 241.2 mm, f/4.16 to 5.88

- lens: US9995918B2/data-1
- source: US9995918B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.8 to 241.2
- f_number: 4.16 to 5.88
- half_field_deg: 13.52 to 3.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 56.8 to 241.2
mm at f/4.16 to 5.88, with a half field of 13.52 to 3.24 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d21 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 56.8 | 4.16 | 13.52 | 5.84 | 28.83 | 13.99 | 4.1 | 14.03 | 39.68 |
| 2 | 133.96 | 5.18 | 5.82 | 41.3 | 12.68 | 7.61 | 4.18 | 13.96 | 62.21 |
| 3 | 241.2 | 5.88 | 3.24 | 60.84 | 1.5 | 9.94 | 3.15 | 14.98 | 71.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.239 | 7.29 | 1.497 / 81.5 | element 1 |
| 2 | -285.954 | 0.2 | air |  |
| 3 | 83.279 | 3 | 1.58306 / 30.2 | element 2, asphere |
| 4 | 47.535 | d4 | air | asphere |
| 5 | -426.758 | 1 | 1.72458 / 50.2 | element 3 |
| 6 | 17.993 | 2.72 | 1.80809 / 22.8 | element 4 |
| 7 | 36.522 | 2.63 | air |  |
| 8 | -31.345 | 0.8 | 1.804 / 46.6 | element 5 |
| 9 | -79.092 | d9 | air |  |
| 10 | -301.698 | 2.62 | 1.804 / 46.6 | element 6 |
| 11 | -44.143 | 0.1 | air |  |
| 12 | 29.827 | 5.21 | 1.497 / 81.5 | element 7 |
| 13 | -48.378 | 1.4 | 1.91665 / 34.2 | element 8 |
| 14 | 275.908 | 6.31 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | -102.909 | 1 | 1.85433 / 32.5 | element 9 |
| 17 | 40.604 | 0.31 | air |  |
| 18 | 57.001 | 3.27 | 1.72916 / 54.7 | element 10 |
| 19 | -48.598 | 0.73 | air |  |
| 20 | 32.333 | 3.42 | 1.65844 / 50.9 | element 11 |
| 21 | -589.109 | d21 | air |  |
| 22 | -93.36 | 1.55 | 1.76182 / 26.5 | element 12 |
| 23 | -38.443 | 2 | air |  |
| 24 | -39.528 | 1 | 1.68437 / 56.6 | element 13 |
| 25 | 32.062 | d25 | air |  |
| 26 | 132.749 | 1.97 | 1.54072 / 47.2 | element 14 |
| 27 | -204.915 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -4.82409E-08 | -3.20726E-10 | -4.69114E-13 | -7.02763E-16 | -1.00869E-19 |
| 4 | 0 | 9.77507E-07 | 3.68942E-10 | -3.61221E-13 | -7.63401E-16 | -1.96184E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.8 | mm | 0.227 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.68 | mm | 0.159 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.52 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 133.96 | mm | 0.536 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.21 | mm | 0.249 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.82 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 241.2 | mm | 0.965 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.05 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.24 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 13.3349): the printed height is that without distortion.
