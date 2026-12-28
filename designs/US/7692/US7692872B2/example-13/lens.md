# Zoom lens, 9 elements, 5.17 to 48.96 mm, f/3.25 to 5.98

- lens: US7692872B2/example-13
- source: US7692872B2
- example: Numerical Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.17 to 48.96
- f_number: 3.25 to 5.98
- half_field_deg: 40.73 to 4.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.17 to 48.96 mm at f/3.25
to 5.98, with a half field of 40.73 to 4.61 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.17 | 3.25 | 40.735 | 0.24 | 15.78 | 3.94 | 3.63 |
| 2 | 8.82 | 4.05 | 24.12 | 3.43 | 11.3 | 7.76 | 3.6 |
| 3 | 15.82 | 4.78 | 13.735 | 8.43 | 7.94 | 11.25 | 3.88 |
| 4 | 28.03 | 5.48 | 7.955 | 12.76 | 5.21 | 14.64 | 3.7 |
| 5 | 48.96 | 5.98 | 4.61 | 16.12 | 1.8 | 16.72 | 3.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.545 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 16.271 | 3.62 | 1.7725 / 49.6 | element 2 |
| 3 | -1866.195 | d3 | air | asphere |
| 4 | 336.502 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 6.696 | 2.45 | air | asphere |
| 6 | -538.834 | 2.11 | 2.0017 / 20.64 | element 4 |
| 7 | -12.049 | 0.7 | 1.83481 / 42.71 | element 5 |
| 8 | 34.337 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 5.566 | 2.38 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -20.592 | 0.24 | air | asphere |
| 12 | 5.325 | 1.46 | 1.497 / 81.54 | element 7 |
| 13 | 26.066 | 0.49 | 2.0033 / 28.27 | element 8 |
| 14 | 3.61 | d14 | air |  |
| 15 | 113.721 | 2.63 | 1.83215 / 52.64 | element 9, asphere |
| 16 | -12.883 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.08364E-06 | 3.41144E-08 | -5.88576E-10 | 2.81863E-12 |
| 4 | 9.661 | -4.478E-05 | -1.20108E-07 | 1.58391E-08 | -1.44111E-10 |
| 5 | 0.487 | 4.93916E-05 | 3.80336E-06 | -9.83565E-08 | -5.00988E-09 |
| 8 | -1.646 | -4.0495E-04 | -5.36331E-06 | 3.14517E-07 | -1.26534E-08 |
| 10 | 1.102 | -1.16204E-03 | -2.33075E-05 | -2.85193E-06 | 2.2237E-08 |
| 11 | -6.79 | 6.43645E-04 | 3.76891E-05 | -4.47964E-06 | 7.00385E-07 |
| 15 | 0 | 1.49732E-05 | -1.23528E-08 | 0 | 0 |
| 16 | 0 | 6.96782E-05 | -2.35661E-06 | 4.80141E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.17 | mm | 0.0207 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.735 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 8.82 | mm | 0.0353 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.12 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.09 | mm | 0.0204 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 15.82 | mm | 0.0633 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.735 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.37 | mm | 0.0215 | printed | TABLE-US-00013 or the text next to it |
| f_4 | focal length | position 4 | 28.03 | mm | 0.112 | printed | TABLE-US-00013 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.955 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00013 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.19 | mm | 0.0208 | printed | TABLE-US-00013 or the text next to it |
| f_5 | focal length | position 5 | 48.96 | mm | 0.196 | printed | TABLE-US-00013 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.61 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00013 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.79 | mm | 0.0245 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful values** `bf_3` (calculated 5.40754), `bf_4` (calculated 5.2234), `bf_5` (calculated
  4.82183): printed BF equals the table spaces with plates in air (total lens length adds up); the
  paraxial focus of the rounded data differs slightly.
