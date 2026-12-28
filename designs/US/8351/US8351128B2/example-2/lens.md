# Zoom lens, 6 elements, 5.13 to 16.31 mm, f/2.88 to 5.27

- lens: US8351128B2/example-2
- source: US8351128B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.13 to 16.31
- f_number: 2.88 to 5.27
- half_field_deg: 33.54 to 13.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus using
the same". It has 6 elements and 3 aspheric surfaces. The focal length is 5.13 to 16.31 mm at f/2.88
to 5.27, with a half field of 33.54 to 13.36 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.13 | 2.88 | 33.54 | 13.1 | 4.21 | 3.86 |
| 2 | 12.58 | 4.48 | 17.11 | 3.21 | 11.86 | 3.85 |
| 3 | 20.04 | 6.07 | 10.94 | 0.68 | 19.5 | 3.85 |
| 4 | 8.86 | 3.68 | 21.56 | 6.08 | 8.03 | 3.85 |
| 5 | 16.31 | 5.27 | 13.36 | 1.66 | 15.68 | 3.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.824 | 1 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 4.576 | 1.67 | air | asphere |
| 3 | 7.068 | 2 | 1.92286 / 18.9 | element 2 |
| 4 | 10.17 | d4 | air |  |
| 5 | infinity | -0.3 | air | stop |
| 6 | 4.01 | 1.7 | 1.84954 / 40.1 | element 3, asphere |
| 7 | 14.951 | 0.5 | 1.80809 / 22.8 | element 4 |
| 8 | 3.353 | 0.68 | air |  |
| 9 | 9.515 | 1 | 1.7725 / 49.6 | element 5 |
| 10 | -28.74 | 0.1 | air |  |
| 11 | infinity | d11 | air |  |
| 12 | 35.056 | 1.3 | 1.60311 / 60.6 | element 6 |
| 13 | -26.345 | d13 | air |  |
| 14 | infinity | 1 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -62.5496 | -3.26308E-04 | 1.21319E-05 | -1.15617E-07 | 2.90934E-10 |
| 2 | -2.98511 | 1.55377E-03 | -1.45275E-05 | 4.52972E-07 | 1.66565E-08 |
| 6 | -0.899768 | 1.19555E-03 | 1.35242E-05 | 4.22012E-06 | -1.90053E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.02 | mm | 0.0201 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.54 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12.58 | mm | 0.0503 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.01 | mm | 0.02 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.11 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 20.04 | mm | 0.0802 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.01 | mm | 0.02 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.94 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 8.86 | mm | 0.0354 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.01 | mm | 0.02 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 21.56 deg, position 4 | 3.5 | mm | 0.07 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 16.31 | mm | 0.0652 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 5.01 | mm | 0.02 | printed | TABLE-US-00002 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 13.36 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.96497), `ih_2` (calculated 3.78132), `ih_4` (calculated
  3.3395): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 5.04064): paraxial focus of the printed spaces is 5.04
  against printed BF 5.01.
