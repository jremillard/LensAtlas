# Zoom lens, 7 elements, 2.16 to 7.43 mm, f/1.45 to 2.75

- lens: US9557544B2/example-4
- source: US9557544B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.16 to 7.43
- f_number: 1.45 to 2.75
- half_field_deg: 48.3 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including zoom lens". It has 7 elements and 2 aspheric surfaces. The focal length is 2.16 to 7.43 mm
at f/1.45 to 2.75, with a half field of 48.3 to 12.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 2.16 | 1.45 | 48.3 | 13.64 | 3 |
| 2 | 4.11 | 1.92 | 22.5 | 5.83 | 5.25 |
| 3 | 7.43 | 2.75 | 12.2 | 1.96 | 9.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1356.085 | 0.4 | 1.883 / 40.8 | element 1 |
| 2 | 11.444 | 1.11 | air |  |
| 3 | -20.156 | 0.4 | 1.83481 / 42.7 | element 2 |
| 4 | 6.335 | 1.29 | air |  |
| 5 | 10.194 | 0.95 | 2.10205 / 16.8 | element 3 |
| 6 | 23.887 | d6 | air |  |
| 7 | infinity | -0.7 | air | stop |
| 8 | 5.282 | 2.3 | 1.6935 / 53.2 | element 4, asphere |
| 9 | 503.803 | 0.15 | air | asphere |
| 10 | 4.971 | 1.16 | 1.48749 / 70.2 | element 5 |
| 11 | 9.228 | 0.4 | 1.92286 / 18.9 | element 6 |
| 12 | 3.792 | 1.12 | air |  |
| 13 | 9.038 | 1.24 | 1.6968 / 55.5 | element 7 |
| 14 | -11.606 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51 / 60 |  |
| 16 | infinity | 1.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -0.00729555 | -8.44011E-05 | -2.69894E-05 | 5.18401E-06 | -1.56963E-07 | 6.04399E-09 |
| 9 | 0 | 1.4707E-03 | -4.22941E-05 | 1.10377E-05 | -2.49627E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.16 | mm | 0.00864 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.98 | mm | 0.0199 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.3 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 4.11 | mm | 0.0164 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.22 | mm | 0.0289 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.5 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 7.43 | mm | 0.0297 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.05 | mm | 0.0442 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.2 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
