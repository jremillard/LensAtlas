# Zoom lens, 6 elements, 5.19 to 16.51 mm, f/2.88 to 5.29

- lens: US8351128B2/example-1
- source: US8351128B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.19 to 16.51
- f_number: 2.88 to 5.29
- half_field_deg: 33.21 to 13.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus using
the same". It has 6 elements and 3 aspheric surfaces. The focal length is 5.19 to 16.51 mm at f/2.88
to 5.29, with a half field of 33.21 to 13.21 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 5.19 | 2.88 | 33.21 | 13.24 | 5.34 |
| 2 | 12.73 | 4.47 | 16.92 | 3.17 | 12.79 |
| 3 | 20.28 | 6.1 | 10.82 | 0.59 | 20.23 |
| 4 | 8.96 | 3.67 | 21.33 | 6.09 | 9.06 |
| 5 | 16.51 | 5.29 | 13.21 | 1.58 | 16.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.709 | 1.1 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 4.538 | 1.77 | air | asphere |
| 3 | 7.172 | 1.9 | 1.92286 / 18.9 | element 2 |
| 4 | 10.392 | d4 | air |  |
| 5 | infinity | -0.3 | air | stop |
| 6 | 4.015 | 1.7 | 1.84954 / 40.1 | element 3, asphere |
| 7 | 14.802 | 0.5 | 1.80809 / 22.8 | element 4 |
| 8 | 3.345 | 0.68 | air |  |
| 9 | 9.704 | 1.05 | 1.7725 / 49.6 | element 5 |
| 10 | -25.626 | 0.1 | air |  |
| 11 | infinity | d11 | air |  |
| 12 | 36.473 | 1.4 | 1.60311 / 60.6 | element 6 |
| 13 | -24.994 | 2.97 | air |  |
| 14 | infinity | 1 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -62.5496 | -3.2633E-04 | 1.21318E-05 | -1.15618E-07 | 2.90934E-10 |
| 2 | -2.98511 | 1.55377E-03 | -1.45275E-05 | 4.52973E-07 | 1.66565E-08 |
| 6 | -0.899768 | 1.19553E-03 | 1.35242E-05 | 4.22012E-06 | -1.90053E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.19 | mm | 0.0208 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.13 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.21 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.73 | mm | 0.0509 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.13 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.92 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 20.28 | mm | 0.0811 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.13 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.82 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 8.96 | mm | 0.0358 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.13 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 21.33 deg, position 4 | 3.5 | mm | 0.07 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 16.51 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.13 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 13.21 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.98248), `ih_2` (calculated 3.78447), `ih_4` (calculated
  3.34828): the printed height is that without distortion.
- **Doubtful value** `bf_5` (calculated 4.14962): BF printed 4.13 for every position; paraxial focus
  there is 4.150.
