# Zoom lens, 7 elements, 8.16 to 23.5 mm, f/2.88 to 5.67

- lens: US7656590B2/example-4
- source: US7656590B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 8.16 to 23.5
- f_number: 2.88 to 5.67
- half_field_deg: 30.48 to 10.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus". It has 7
elements and 6 aspheric surfaces. The focal length is 8.16 to 23.5 mm at f/2.88 to 5.67, with a half
field of 30.48 to 10.69 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 8.16 | 2.88 | 30.48 | 13.45 | 1.51 | 2.5 | 4.02 |
| 2 | 10.44 | 3.36 | 23.64 | 10.38 | 4.03 | 2.78 | 3.28 |
| 3 | 13.55 | 3.91 | 18.22 | 7.12 | 6.73 | 2.76 | 2.85 |
| 4 | 18.12 | 4.77 | 13.745 | 4.57 | 9.17 | 4.05 | 2.25 |
| 5 | 23.5 | 5.67 | 10.69 | 2.4 | 11.92 | 4.98 | 2.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.911 | 0.8 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 12.725 | 0.8 | 1.63494 / 23.22 | element 2 |
| 3 | 30.29 | d3 | air | asphere |
| 4 | infinity | 0 | air | stop |
| 5 | 6.081 | 1.6 | 1.7432 / 49.34 | element 3, asphere |
| 6 | -22.773 | 0.15 | air | asphere |
| 7 | 10.604 | 1.69 | 1.83481 / 42.71 | element 4 |
| 8 | 134.114 | 0.52 | 1.80518 / 25.42 | element 5 |
| 9 | 3.704 | d9 | air |  |
| 10 | 56.233 | 0.8 | 1.52542 / 55.78 | element 6 |
| 11 | 17.069 | d11 | air | asphere |
| 12 | 134.146 | 2.18 | 1.8061 / 40.92 | element 7 |
| 13 | -10.349 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.051 | 5.07602E-06 | 1.30112E-05 | -2.87458E-07 | 2.32505E-09 |
| 3 | 26.006 | -2.3513E-04 | 1.12544E-05 | -1.09983E-07 | -4.61435E-09 |
| 5 | -1.634 | -9.1699E-05 | -1.18179E-04 | 1.12848E-05 | -2.01021E-06 |
| 6 | -37.172 | -7.71139E-04 | -1.00279E-04 | 5.88476E-06 | -1.42926E-06 |
| 11 | 0 | 2.19655E-04 | 2.87695E-06 | -1.81203E-06 | 4.76216E-08 |
| 13 | -2.283 | -1.17618E-04 | -2.42901E-08 | 6.63928E-08 | 1.33E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.48 deg, position 1 | 4.55 | mm | 0.091 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.67 | mm | 0.0227 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.44 | mm | 0.0418 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.64 deg, position 2 | 4.55 | mm | 0.091 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.94 | mm | 0.0198 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 13.55 | mm | 0.0542 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 18.22 deg, position 3 | 4.55 | mm | 0.091 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.51 | mm | 0.018 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 18.12 | mm | 0.0725 | printed | TABLE-US-00004 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 13.745 deg, position 4 | 4.55 | mm | 0.091 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 3.9 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 23.5 | mm | 0.094 | printed | TABLE-US-00004 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 10.69 deg, position 5 | 4.55 | mm | 0.091 | printed | TABLE-US-00004 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 3.71 | mm | 0.0148 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful value** `bf_1` (calculated 5.64145): the patent means something else, or the number is
  misprinted.
- **Doubtful values** `bf_2` (calculated 4.89883), `bf_3` (calculated 4.45707), `bf_4` (calculated
  3.82948), `bf_5` (calculated 3.60755): printed BF equals the table spaces with plates as
  thickness/index; the paraxial focus of the rounded data is shorter.
