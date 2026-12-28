# Zoom lens, 9 elements, 26.52 to 55 mm, f/4.63 to 6.49

- lens: US12517333B2/example-4
- source: US12517333B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26.52 to 55
- f_number: 4.63 to 6.49
- half_field_deg: 34.19 to 20.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 4 aspheric surfaces. The focal length is 26.52 to 55 mm at f/4.63
to 6.49, with a half field of 34.19 to 20.54 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 26.52 | 4.63 | 34.19 | 47.8 | 12.86 | 4.53 | 2.5 | 11.57 |
| 2 | 40.09 | 5.88 | 26.4 | 18.28 | 15.19 | 2.19 | 11.89 | 11.28 |
| 3 | 55 | 6.49 | 20.54 | 1.05 | 14.62 | 2.76 | 21.29 | 11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1120.94 | 1.4 | 1.63854 / 55.4 | element 1 |
| 2 | 29.481 | 9.39 | air |  |
| 3 | -105.871 | 3.3 | 1.5311 / 55.9 | element 2, asphere |
| 4 | -390.341 | 0.15 | air | asphere |
| 5 | 37.169 | 5.61 | 2.001 / 29.1 | element 3 |
| 6 | 55.239 | d6 | air |  |
| 7 | 22.578 | 3.84 | 1.8515 / 40.8 | element 4 |
| 8 | -4398.814 | 3.78 | air |  |
| 9 | -49.047 | 3.04 | 1.76182 / 26.5 | element 5 |
| 10 | 19.94 | 0.38 | air |  |
| 11 | 38.988 | 1.7 | 1.7725 / 49.6 | element 6 |
| 12 | -50.78 | 1.49 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | infinity | 8.31 | air |  |
| 15 | -60.43 | 2.44 | 1.53775 / 74.7 | element 7 |
| 16 | -28.373 | d16 | air |  |
| 17 | 27.547 | 3.42 | 1.5311 / 55.9 | element 8, asphere |
| 18 | 19.381 | d18 | air | asphere |
| 19 | -476.759 | 2.53 | 1.98612 / 16.5 | element 9 |
| 20 | -139.384 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.73506E-05 | -5.81504E-08 | 2.33643E-10 | -4.73065E-13 | 3.72284E-16 |
| 4 | 278.976 | 1.77155E-05 | -5.7309E-08 | 2.47146E-10 | -5.30598E-13 | 4.44306E-16 |
| 17 | 0 | -1.1524E-04 | 1.0898E-07 | 1.09284E-09 | -9.51817E-12 | 2.49887E-14 |
| 18 | 0 | -1.4213E-04 | 2.49994E-07 | 5.94173E-11 | -4.17813E-12 | 1.06545E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.52 | mm | 0.106 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.57 | mm | 0.0463 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.19 deg, position 1 | 18.02 | mm | 0.36 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 40.09 | mm | 0.16 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 11.28 | mm | 0.0451 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.4 deg, position 2 | 19.9 | mm | 0.398 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 11 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 20.54 deg, position 3 | 20.61 | mm | 0.412 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 15.7032), `ih_2` (calculated 18.7578), `ih_3` (calculated
  20.1054): the printed height is that without distortion.
