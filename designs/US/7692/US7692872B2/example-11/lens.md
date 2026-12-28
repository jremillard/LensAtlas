# Zoom lens, 9 elements, 5.13 to 49.36 mm, f/3.2 to 6.03

- lens: US7692872B2/example-11
- source: US7692872B2
- example: Numerical Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.13 to 49.36
- f_number: 3.2 to 6.03
- half_field_deg: 40.79 to 4.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.13 to 49.36 mm at f/3.2
to 6.03, with a half field of 40.79 to 4.46 degrees. The table gives 5 positions.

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
| 1 | 5.13 | 3.2 | 40.79 | 0.18 | 15.82 | 2.78 | 3.92 |
| 2 | 8.88 | 4.12 | 23.625 | 3.37 | 11.68 | 7.64 | 3.62 |
| 3 | 15.73 | 4.84 | 13.53 | 8.37 | 8.42 | 11.28 | 3.81 |
| 4 | 28.05 | 5.46 | 7.74 | 12.9 | 5.46 | 14.36 | 3.66 |
| 5 | 49.36 | 6.03 | 4.465 | 16.11 | 1.81 | 16.57 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.015 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 16.974 | 3.62 | 1.7725 / 49.6 | element 2 |
| 3 | -253.655 | d3 | air | asphere |
| 4 | -243.002 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 7.12 | 2.31 | air | asphere |
| 6 | 544.958 | 2.28 | 1.92286 / 20.88 | element 4 |
| 7 | -11.937 | 0.8 | 1.83481 / 42.71 | element 5 |
| 8 | 41.477 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 6.151 | 2.4 | 1.83215 / 52.64 | element 6, asphere |
| 11 | -35.853 | 0.11 | air | asphere |
| 12 | 5.789 | 1.46 | 1.497 / 81.54 | element 7 |
| 13 | 56.461 | 0.72 | 2.0033 / 28.27 | element 8 |
| 14 | 3.69 | d14 | air |  |
| 15 | 36.03 | 3.21 | 1.76802 / 49.24 | element 9, asphere |
| 16 | -13.321 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.81732E-06 | -1.87037E-09 | -1.5532E-10 | 9.02677E-13 |
| 4 | 9.661 | -3.9328E-05 | -2.00203E-07 | 3.14929E-08 | -3.33174E-10 |
| 5 | 0.42 | 1.01051E-05 | 4.74267E-06 | -3.60845E-07 | 1.07778E-08 |
| 8 | -2.31 | -3.40789E-04 | -1.41899E-06 | 4.66531E-08 | -4.58829E-09 |
| 10 | 1.136 | -8.36807E-04 | -1.43011E-05 | -2.79474E-06 | 1.19726E-07 |
| 11 | -2.974 | 4.74908E-04 | 2.49079E-05 | -4.47656E-06 | 5.01551E-07 |
| 15 | 0 | 6.9323E-05 | -4.75813E-06 | 0 | 0 |
| 16 | 0 | 1.85197E-04 | -6.73714E-06 | 3.90176E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.79 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.4 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 8.88 | mm | 0.0355 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.625 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.11 | mm | 0.0204 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 15.73 | mm | 0.0629 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.53 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.3 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_4 | focal length | position 4 | 28.05 | mm | 0.112 | printed | TABLE-US-00011 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.74 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00011 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.15 | mm | 0.0206 | printed | TABLE-US-00011 or the text next to it |
| f_5 | focal length | position 5 | 49.36 | mm | 0.197 | printed | TABLE-US-00011 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.465 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00011 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.46 | mm | 0.0247 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful values** `bf_2` (calculated 5.14012), `bf_4` (calculated 5.20895), `bf_5` (calculated
  4.5384): printed BF equals the table spaces with plates in air (total lens length adds up); the
  paraxial focus of the rounded data differs slightly.
