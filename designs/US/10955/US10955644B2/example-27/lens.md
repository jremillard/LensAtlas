# Zoom lens, 21 elements, 152.25 to 393.11 mm, f/4.58

- lens: US10955644B2/example-27
- source: US10955644B2
- example: Example 27, TABLE-US-00029 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 152.25 to 393.11
- f_number: 4.58
- half_field_deg: 4.11 to 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 21 elements and 2 aspheric surfaces. The
focal length is 152.25 to 393.11 mm at f/4.58, with a half field of 4.11 to 1.58 degrees. The table
gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 152.25 | 4.58 | 4.105 | 58.72 | 52.89 | 5.24 | 22.95 | 2.08 |
| 2 | 244.93 | 4.58 | 2.55 | 84.9 | 26.77 | 6.8 | 20.29 | 3.12 |
| 3 | 393.11 | 4.58 | 1.585 | 108.78 | 2.63 | 2.93 | 24.71 | 2.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.227 | 11.73 | 1.48749 / 70.23 | element 1 |
| 2 | 2973.253 | 0.2 | air |  |
| 3 | 138.335 | 3 | 1.673 / 38.26 | element 2 |
| 4 | 75.845 | 16.95 | 1.43875 / 94.66 | element 3 |
| 5 | 985.334 | d5 | air |  |
| 6 | -436.095 | 3.94 | 1.85478 / 24.8 | element 4 |
| 7 | -74.917 | 1.6 | 1.48749 / 70.23 | element 5 |
| 8 | 49.184 | 2.84 | 1.8 / 29.84 | element 6 |
| 9 | 62.645 | 5.78 | air |  |
| 10 | -71.98 | 1.5 | 1.83481 / 42.71 | element 7 |
| 11 | 194.121 | d11 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | 70.532 | 5.97 | 1.497 / 81.54 | element 8, asphere |
| 14 | -111.78 | 3.27 | air | asphere |
| 15 | -638.347 | 1.5 | 1.84666 / 23.78 | element 9 |
| 16 | 129.89 | 6.64 | 1.43875 / 94.66 | element 10 |
| 17 | -65.692 | 0.2 | air |  |
| 18 | 82.485 | 16.58 | 1.43875 / 94.66 | element 11 |
| 19 | -45.906 | d19 | air |  |
| 20 | 183.146 | 1.1 | 1.7725 / 49.6 | element 12 |
| 21 | 25.017 | 2.5 | 1.85478 / 24.8 | element 13 |
| 22 | 36.54 | d22 | air |  |
| 23 | 71.798 | 1 | 1.58144 / 40.75 | element 14 |
| 24 | 26.976 | d24 | air |  |
| 25 | 30.066 | 3.13 | 1.43875 / 94.66 | element 15 |
| 26 | 327.127 | 1.89 | air |  |
| 27 | 205.926 | 2.45 | 1.85478 / 24.8 | element 16 |
| 28 | -49.304 | 0.9 | 1.59282 / 68.63 | element 17 |
| 29 | 37.671 | 2.29 | air |  |
| 30 | -77.012 | 0.9 | 1.7725 / 49.6 | element 18 |
| 31 | 47.424 | 3.19 | air |  |
| 32 | 45.955 | 5.4 | 1.58313 / 59.38 | element 19 |
| 33 | -91.431 | 23.51 | air |  |
| 34 | 37.861 | 8.37 | 1.65412 / 39.68 | element 20 |
| 35 | -88.792 | 1.3 | 1.92286 / 20.88 | element 21 |
| 36 | 138.592 | 35.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.62615E-06 | 5.45187E-09 | -1.06603E-11 | 2.59025E-14 |
| 14 | 0 | 2.98721E-06 | 6.43178E-09 | -1.12044E-11 | 2.95382E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 152.25 | mm | 0.609 | printed | TABLE-US-00029 or the text next to it |
| f_2 | focal length | position 2 | 244.93 | mm | 0.98 | printed | TABLE-US-00029 or the text next to it |
| f_3 | focal length | position 3 | 393.11 | mm | 1.57 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
