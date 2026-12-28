# Zoom lens, 11 elements, 4.39 to 35.84 mm, f/2.75 to 4.63

- lens: US7982967B2/example-7
- source: US7982967B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.39 to 35.84
- f_number: 2.75 to 4.63
- half_field_deg: 38.47 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 4.39 to 35.84
mm at f/2.75 to 4.63, with a half field of 38.47 to 6.17 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.39 | 2.75 | 38.47 | 0.7 | 35.3 | 9.92 | 5.84 | 5.5 | 1.002872 |
| 2 | 13.75 | 3.75 | 15.74 | 16.48 | 11.51 | 5.81 | 5.22 | 14.75 | 1.004777 |
| 3 | 125.92 | 6 | 1.76 | 55.87 | 1.93 | 1.49 | 32.13 | 3.42 | 1.023721 |
| 4 | 5.74 | 2.96 | 34.04 | 2.94 | 27.5 | 8.23 | 6.7 | 6.55 | 1.004919 |
| 5 | 35.84 | 4.63 | 6.17 | 36.93 | 2.5 | 6.55 | 4.7 | 22.6 | 1.020329 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.87 | 1.7 | 1.8061 / 33.3 | element 1 |
| 2 | 47.383 | 5.3 | 1.497 / 81.5 | element 2 |
| 3 | -431.126 | 0.2 | air |  |
| 4 | 48.175 | 3.3 | 1.60311 / 60.6 | element 3 |
| 5 | 347.98 | d5 | air |  |
| 6 | 89.863 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 8.674 | 5.4 | air |  |
| 8 | -41.171 | 0.7 | 1.883 / 40.8 | element 5 |
| 9 | 29.535 | 0.2 | air |  |
| 10 | 17.572 | 2.2 | 1.94595 / 18 | element 6 |
| 11 | 116.349 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.006 | 3 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -36.04 | 2.02 | air | asphere |
| 15 | 22.063 | 0.7 | 1.84666 / 23.9 | element 8 |
| 16 | 8.394 | 0.7 | air |  |
| 17 | 83.073 | 2 | 1.48749 / 70.2 | element 9 |
| 18 | -27.942 | 0.3 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 18.534 | 2 | 1.48749 / 70.2 | element 10 |
| 21 | 36.405 | d21 | air |  |
| 22 | 14.99 | 1 | 1.48749 / 70.2 | element 11 |
| 23 | 21.174 | 1.77 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.774474 | -2.49188E-05 | -1.48696E-07 | 3.86239E-09 |
| 14 | 10.7707 | 7.88392E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.0176 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.43 | mm | 0.0137 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.47 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 13.75 | mm | 0.055 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.43 | mm | 0.0137 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.74 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 125.92 | mm | 0.504 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.43 | mm | 0.063 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.76 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_4 | focal length | position 4 | 5.74 | mm | 0.023 | printed | TABLE-US-00007 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 3.43 | mm | 0.0137 | printed | TABLE-US-00007 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 34.04 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_5 | focal length | position 5 | 35.84 | mm | 0.143 | printed | TABLE-US-00007 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 3.43 | mm | 0.0179 | printed | TABLE-US-00007 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 6.17 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.04394), `ih_4` (calculated 3.56731): the printed height
  is that without distortion.
- **Doubtful value** `bf_5` (calculated 3.44982): printed BF 3.43 is the fixed sum of the rear
  spaces; paraxial focus 3.450 from the rounded table.
