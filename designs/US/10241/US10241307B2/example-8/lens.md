# Telephoto lens, 19 elements, 391.98 mm, f/4.08

- lens: US10241307B2/example-8
- source: US10241307B2
- example: Example 8, TABLE-US-00008 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 391.98
- f_number: 4.08
- half_field_deg: 1.59
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus including the same". It has 19 elements and one aspheric surface. The focal length is
391.98 mm at f/4.08, with a half field of 1.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.595 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.546 | 10 | 1.48749 / 70.23 | element 1 |
| 2 | -1406.852 | 2 | air |  |
| 3 | 80.992 | 17 | 1.497 / 81.54 | element 2 |
| 4 | 837.994 | 0.7 | 1.6 / 41 | element 3 |
| 5 | 225.921 | 53.21 | air | asphere |
| 6 | 124.468 | 3.2 | 1.83481 / 42.73 | element 4 |
| 7 | 44.039 | 11 | 1.43875 / 94.66 | element 5 |
| 8 | 147.154 | 0.4 | air |  |
| 9 | 53.474 | 9.8 | 1.43875 / 94.66 | element 6 |
| 10 | -114.559 | 2.9 | 1.7725 / 49.6 | element 7 |
| 11 | 115.702 | 25.05 | air |  |
| 12 | 107.147 | 7.8 | 1.71736 / 29.52 | element 8 |
| 13 | -77.114 | 2 | 1.91082 / 35.25 | element 9 |
| 14 | -665.155 | 3.33 | air |  |
| 15 | infinity | 21.25 | air | stop |
| 16 | 278.186 | 2.1 | 1.8081 / 22.76 | element 10 |
| 17 | -100.028 | 0.8 | 1.713 / 53.87 | element 11 |
| 18 | 32.155 | 23.21 | air |  |
| 19 | 39.029 | 5.4 | 1.43875 / 94.66 | element 12 |
| 20 | -97.053 | 3.91 | air |  |
| 21 | 43.671 | 2.45 | 1.92286 / 20.88 | element 13 |
| 22 | 158.301 | 0.9 | 1.618 / 63.4 | element 14 |
| 23 | 17.805 | 3.92 | air |  |
| 24 | -43.778 | 0.9 | 1.6968 / 55.53 | element 15 |
| 25 | 84.322 | 3.31 | air |  |
| 26 | 37.705 | 8.04 | 1.74951 / 35.33 | element 16 |
| 27 | -35.693 | 1.8 | 1.92286 / 20.88 | element 17 |
| 28 | 63.424 | 0.3 | air |  |
| 29 | 41.873 | 8.63 | 1.74077 / 27.79 | element 18 |
| 30 | -23.209 | 2.3 | 1.92286 / 20.88 | element 19 |
| 31 | -60.07 | 32.98 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -7.35194E-09 | -6.5969E-13 | -2.29181E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 391.98 | mm | 1.57 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
