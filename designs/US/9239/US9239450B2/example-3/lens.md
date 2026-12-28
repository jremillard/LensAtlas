# Zoom lens, 10 elements, 2.15 to 41.33 mm, f/1.85 to 3.4

- lens: US9239450B2/example-3
- source: US9239450B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.15 to 41.33
- f_number: 1.85 to 3.4
- half_field_deg: 35.81 to 1.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-pickup apparatus having
the same". It has 10 elements and 3 aspheric surfaces. The focal length is 2.15 to 41.33 mm at
f/1.85 to 3.4, with a half field of 35.81 to 1.59 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 2.15 | 1.85 | 35.81 | 0.65 | 21.29 | 5.32 | 5.32 |
| 2 | 4.14 | 2.39 | 17.18 | 7.51 | 14.44 | 4.28 | 6.36 |
| 3 | 41.33 | 3.4 | 1.59 | 20.24 | 1.7 | 4.17 | 6.47 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.043 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 20.457 | 0 | air |  |
| 3 | 20.457 | 3.4 | 1.60311 / 60.6 | element 2 |
| 4 | -408.794 | 0.2 | air |  |
| 5 | 20.317 | 1.85 | 1.804 / 46.6 | element 3 |
| 6 | 62.895 | d6 | air |  |
| 7 | 121.383 | 0.5 | 1.883 / 40.8 | element 4 |
| 8 | 4.776 | 2.3 | air |  |
| 9 | -14.967 | 0.5 | 1.804 / 46.6 | element 5 |
| 10 | 10.483 | 0.46 | air |  |
| 11 | 9.625 | 1.42 | 1.92286 / 18.9 | element 6 |
| 12 | 104.343 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 10.66 | 1.7 | 1.58313 / 59.4 | element 7, asphere |
| 15 | 44.597 | d15 | air |  |
| 16 | 8.646 | 1.98 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -43.414 | 0.22 | air | asphere |
| 18 | 16.689 | 0.5 | 1.80518 / 25.4 | element 9 |
| 19 | 4.515 | 2.67 | 1.51742 / 52.4 | element 10 |
| 20 | -18.901 | d20 | air |  |
| 21 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -5.11436 | 2.9201E-04 | -4.95346E-06 | -4.82938E-08 | 0 |
| 16 | -0.464721 | 1.40584E-04 | -1.28735E-05 | 2.44096E-06 | -1.10622E-07 |
| 17 | -14.6136 | 2.72469E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.15 | mm | 0.0086 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.18 | mm | 0.0287 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.81 deg, position 1 | 1.55 | mm | 0.031 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 4.14 | mm | 0.0166 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.22 | mm | 0.0329 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.18 deg, position 2 | 1.28 | mm | 0.0256 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 41.33 | mm | 0.165 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.32 | mm | 0.0333 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.59 deg, position 3 | 1.15 | mm | 0.023 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 1.38581): the printed height is that without distortion.
