# Zoom lens, 11 elements, 14.4 to 14.95 mm, f/4.11 to 3.54

- lens: US9897788B2/example-2
- source: US9897788B2
- example: Numerical Example 2, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 14.4 to 14.95
- f_number: 4.11 to 3.54
- half_field_deg: 56.35 to 55.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus, and
optical device". It has 11 elements and 3 aspheric surfaces. The focal length is 14.4 to 14.95 mm at
f/4.11 to 3.54, with a half field of 56.35 to 55.36 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 | d8 | d10 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.4 | 4.11 | 56.35 | 11.7 | 13.58 | 1 | 28.11 | 4.4 | 38 |
| 2 | 17 | 4.12 | 51.84 | 11.7 | 13.58 | 1 | 17.23 | 5.34 | 41.36 |
| 3 | 23.3 | 4.12 | 42.88 | 11.7 | 13.58 | 1 | 0.5 | 7.45 | 49.74 |
| 4 | 14.95 | 3.54 | 55.36 | 20.7 | 4.58 | 2.4 | 26.71 | 4.4 | 38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.221 | 3 | 1.883 / 40.8 | element 1 |
| 2 | 30.036 | d2 | air |  |
| 3 | 39.029 | 3 | 1.7725 / 49.6 | element 2 |
| 4 | 22.163 | d4 | air | asphere |
| 5 | 31.408 | 2 | 1.497 / 81.5 | element 3 |
| 6 | 15.811 | 17.67 | air | asphere |
| 7 | -43.849 | 1.5 | 1.53775 / 74.7 | element 4 |
| 8 | -291.121 | d8 | air |  |
| 9 | 63.361 | 4.42 | 1.7495 / 35.3 | element 5 |
| 10 | -181.295 | d10 | air |  |
| 11 | infinity | 0 | air |  |
| 12 | 19.945 | 1 | 1.85478 / 24.8 | element 6 |
| 13 | 15.824 | 4.86 | 1.57501 / 41.5 | element 7 |
| 14 | -45.2 | 1.63 | air |  |
| 15 | -30.862 | 1 | 1.62052 / 58.4 | element 8 |
| 16 | 66.542 | d16 | air |  |
| 17 | infinity | 3.21 | air | stop |
| 18 | 15.825 | 5.13 | 1.497 / 81.5 | element 9 |
| 19 | -32.628 | 0.3 | air |  |
| 20 | -70.502 | 0.8 | 1.91082 / 35.3 | element 10 |
| 21 | 14.573 | 3.38 | 1.58313 / 59.4 | element 11 |
| 22 | -89.327 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.688974 | -2.50316E-06 | -7.2342E-09 | 3.38423E-11 | -8.47767E-14 | 1.04407E-16 | -5.30401E-20 |
| 6 | -0.426124 | 6.08577E-06 | -2.21942E-09 | -1.22356E-10 | 6.52737E-13 | -1.51921E-15 | 0 |
| 22 | 0 | 6.2859E-05 | 2.0336E-08 | 1.09045E-08 | -2.43925E-10 | 2.3377E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 56.35 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.36 | mm | 0.165 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 51.84 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.74 | mm | 0.199 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 42.88 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 14.95 | mm | 0.0598 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 38 | mm | 0.152 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 55.36 deg, position 4 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_4` (calculated 19.6292): the printed height is that without distortion.
