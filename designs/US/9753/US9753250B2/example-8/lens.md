# Camera lens, 11 elements, 14.72 mm, f/2.04

- lens: US9753250B2/example-8
- source: US9753250B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.72
- f_number: 2.04
- half_field_deg: 39.13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 11 elements and 6 aspheric surfaces. The focal length is 14.72 mm at f/2.04,
with a half field of 39.13 degrees.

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
- Half field: 39.135 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.057 | 1.5 | 1.603 / 65.44 | element 1 |
| 2 | 10.899 | 7.7 | air |  |
| 3 | 79.823 | 2.5 | 1.92286 / 20.88 | element 2 |
| 4 | -22227.442 | 0.01 | 1.56384 / 60.67 | element 3 |
| 5 | -22227.442 | 1.2 | 1.68893 / 31.07 | element 4 |
| 6 | 17.335 | 11.08 | air |  |
| 7 | 19.55 | 5 | 1.58313 / 59.38 | element 5, asphere |
| 8 | -18.708 | 1.5 | air | asphere |
| 9 | infinity | 3.2 | air | stop |
| 10 | -47.218 | 1.1 | 1.72916 / 54.68 | element 6, asphere |
| 11 | 26.718 | 4.34 | air | asphere |
| 12 | 54.707 | 4 | 1.497 / 81.54 | element 7 |
| 13 | -19.123 | 0.4 | air |  |
| 14 | 19.365 | 5 | 1.83481 / 42.72 | element 8 |
| 15 | -37.144 | 0.01 | 1.56384 / 60.67 | element 9 |
| 16 | -37.144 | 1.2 | 1.80518 / 25.42 | element 10 |
| 17 | 16.773 | 2.13 | air |  |
| 18 | 84.474 | 2.5 | 1.4971 / 81.56 | element 11, asphere |
| 19 | -130.934 | 13.68 | air | asphere |
| 20 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -3.64437E-05 | -7.01941E-08 | 2.60726E-11 |
| 8 | 0 | 2.33565E-05 | -1.07303E-08 | 2.66387E-10 |
| 10 | 0 | 1.72953E-05 | 0 | 0 |
| 11 | 0 | 3.25926E-05 | 0 | 0 |
| 18 | 0 | -5.69194E-05 | 3.41816E-07 | -6.89837E-10 |
| 19 | 0 | -7.73276E-06 | 4.3479E-07 | 4.99868E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.72 | mm | 0.0589 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.135 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
