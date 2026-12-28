# Zoom lens, 11 elements, 5.15 to 50.36 mm, f/3.4 to 5.77

- lens: US7830612B2/example-6
- source: US7830612B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 50.36
- f_number: 3.4 to 5.77
- half_field_deg: 36.8 to 4.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kanushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 3 aspheric surfaces. The focal length is 5.15 to 50.36
mm at f/3.4 to 5.77, with a half field of 36.8 to 4.37 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.4 | 36.8 | 0.68 | 12.68 | 1.22 | 3.09 | 5 |
| 2 | 15.41 | 4.58 | 14.03 | 12.96 | 4.95 | 2.54 | 7.73 | 4.05 |
| 3 | 50.36 | 5.77 | 4.37 | 24.6 | 1.01 | 2.1 | 13.52 | 3.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.487 | 1.15 | 1.84666 / 23.9 | element 1 |
| 2 | 27.522 | 3.65 | 1.48749 / 70.2 | element 2 |
| 3 | -182.544 | 0.2 | air |  |
| 4 | 32.533 | 2.03 | 1.713 / 53.9 | element 3 |
| 5 | 116.441 | d5 | air |  |
| 6 | 253.91 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 5.823 | 2.5 | air |  |
| 8 | -21.927 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 19.018 | 0.22 | air |  |
| 10 | 10.866 | 1.53 | 1.92286 / 18.9 | element 6 |
| 11 | 62.902 | d11 | air |  |
| 12 | 13.143 | 1.91 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -12.88 | 1.58 | air | asphere |
| 14 | infinity | 1.97 | air | stop |
| 15 | 66.373 | 0.9 | 1.92286 / 18.9 | element 8 |
| 16 | 9.666 | 0.1 | air |  |
| 17 | 11.022 | 1.67 | 1.7725 / 49.6 | element 9 |
| 18 | -10.269 | d18 | air |  |
| 19 | 26.314 | 0.8 | 1.6935 / 53.2 | element 10 |
| 20 | 5.731 | d20 | air | asphere |
| 21 | -157.045 | 1.8 | 1.83481 / 42.7 | element 11 |
| 22 | -12.096 | d22 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -2.39987 | -1.26814E-04 | 2.25922E-05 | -1.4725E-06 | -1.37571E-10 |
| 13 | -5.1062 | 7.59035E-05 | 2.25827E-05 | -9.87818E-07 | -3.53221E-11 |
| 20 | 0.267619 | 8.01417E-05 | -8.57578E-06 | -9.35838E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.89 | mm | 0.0236 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.8 deg, position 1 | 3.85 | mm | 0.077 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 15.41 | mm | 0.0616 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.94 | mm | 0.0198 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.03 deg, position 2 | 3.85 | mm | 0.077 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 50.36 | mm | 0.201 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.12 | mm | 0.0252 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.37 deg, position 3 | 3.85 | mm | 0.077 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
- **Doubtful values** `ih_1` (calculated 3.66758), `ih_2` (calculated 4.15803): the printed height
  is that without distortion.
- **Doubtful value** `bf_3` (calculated 4.05472): printed BF 4.12 equals the table spaces; paraxial
  focus of the rounded data is 4.055.
