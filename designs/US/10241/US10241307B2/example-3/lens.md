# Telephoto lens, 19 elements, 391.51 mm, f/4.06

- lens: US10241307B2/example-3
- source: US10241307B2
- example: Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 391.51
- f_number: 4.06
- half_field_deg: 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus including the same". It has 19 elements and one aspheric surface. The focal length is
391.51 mm at f/4.06, with a half field of 1.58 degrees.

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
- Half field: 1.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.829 | 12 | 1.48749 / 70.23 | element 1 |
| 2 | 1556.845 | 13 | air |  |
| 3 | 78.913 | 15 | 1.43875 / 94.66 | element 2 |
| 4 | 271.394 | 29.5 | air |  |
| 5 | 168.782 | 3.4 | 1.804 / 46.58 | element 3 |
| 6 | 49.568 | 12.1 | 1.43875 / 94.66 | element 4 |
| 7 | 291.118 | 1.55 | air |  |
| 8 | 83.191 | 12.2 | 1.43875 / 94.66 | element 5 |
| 9 | -102.344 | 3 | 1.6968 / 55.53 | element 6 |
| 10 | 419.681 | 25.05 | air | asphere |
| 11 | 497.116 | 8 | 1.72151 / 29.23 | element 7 |
| 12 | -47.058 | 2.7 | 1.90366 / 31.32 | element 8 |
| 13 | -196.236 | 7 | air |  |
| 14 | infinity | 19 | air | stop |
| 15 | 245.299 | 2.1 | 1.8081 / 22.76 | element 9 |
| 16 | -128.004 | 0.85 | 1.804 / 46.58 | element 10 |
| 17 | 35.052 | 28.41 | air |  |
| 18 | 31.126 | 1 | 1.92286 / 20.88 | element 11 |
| 19 | 24.901 | 5 | 1.48749 / 70.23 | element 12 |
| 20 | -128.917 | 3.6 | air |  |
| 21 | 112.269 | 3 | 1.8081 / 22.76 | element 13 |
| 22 | -46.676 | 0.9 | 1.734 / 51.47 | element 14 |
| 23 | 22.422 | 3.85 | air |  |
| 24 | -41.208 | 0.9 | 1.755 / 52.32 | element 15 |
| 25 | 72.18 | 3.44 | air |  |
| 26 | 50.663 | 6.77 | 1.738 / 32.26 | element 16 |
| 27 | -32.312 | 2.5 | 1.92286 / 20.88 | element 17 |
| 28 | -78.822 | 0.2 | air |  |
| 29 | 75.046 | 7.5 | 1.738 / 32.26 | element 18 |
| 30 | -27.201 | 2.3 | 1.92286 / 20.88 | element 19 |
| 31 | -75.38 | 31.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -2.15E-07 | -7.35663E-11 | -1.26184E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 391.51 | mm | 1.57 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
