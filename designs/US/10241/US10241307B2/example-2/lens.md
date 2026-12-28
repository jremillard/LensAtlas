# Telephoto lens, 19 elements, 392.15 mm, f/4.07

- lens: US10241307B2/example-2
- source: US10241307B2
- example: Example 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.15
- f_number: 4.07
- half_field_deg: 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus including the same". It has 19 elements and one aspheric surface. The focal length is
392.15 mm at f/4.07, with a half field of 1.58 degrees.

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
- Half field: 1.585 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 190.113 | 12.1 | 1.48749 / 70.23 | element 1 |
| 2 | -1651.724 | 2 | air |  |
| 3 | 66.543 | 19.2 | 1.43875 / 94.66 | element 2 |
| 4 | 316.47 | 18 | air | asphere |
| 5 | 156.048 | 3.4 | 1.788 / 47.37 | element 3 |
| 6 | 44.897 | 15 | 1.43875 / 94.66 | element 4 |
| 7 | 371.143 | 1.25 | air |  |
| 8 | 54.09 | 9.2 | 1.43875 / 94.66 | element 5 |
| 9 | 172.719 | 3 | 1.6968 / 55.53 | element 6 |
| 10 | 61.309 | 24.1 | air |  |
| 11 | 706.435 | 6.12 | 1.74077 / 27.79 | element 7 |
| 12 | -49.807 | 1.7 | 1.90366 / 31.32 | element 8 |
| 13 | -290.31 | 9.28 | air |  |
| 14 | infinity | 17 | air | stop |
| 15 | 232.314 | 2.1 | 1.8081 / 22.76 | element 9 |
| 16 | -95.98 | 0.85 | 1.83481 / 42.73 | element 10 |
| 17 | 38.485 | 30.26 | air |  |
| 18 | 31.056 | 1 | 1.92286 / 20.88 | element 11 |
| 19 | 23.376 | 5 | 1.48749 / 70.23 | element 12 |
| 20 | -119.067 | 3.6 | air |  |
| 21 | 165.029 | 3 | 1.8081 / 22.76 | element 13 |
| 22 | -39.727 | 0.9 | 1.734 / 51.47 | element 14 |
| 23 | 22.035 | 3.9 | air |  |
| 24 | -43.79 | 0.9 | 1.755 / 52.32 | element 15 |
| 25 | 91.031 | 3.3 | air |  |
| 26 | 49.754 | 8 | 1.69895 / 30.13 | element 16 |
| 27 | -34.128 | 2.2 | 1.92286 / 20.88 | element 17 |
| 28 | -69.617 | 0.2 | air |  |
| 29 | 58.922 | 7.5 | 1.738 / 32.26 | element 18 |
| 30 | -34.803 | 2.3 | 1.94595 / 17.98 | element 19 |
| 31 | -111.115 | 31.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 9.469E-08 | -4.18324E-12 | 1.5E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.15 | mm | 1.57 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
