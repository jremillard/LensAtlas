# Telephoto lens, 19 elements, 490 mm, f/4.07

- lens: US10241307B2/table-7
- source: US10241307B2
- example: Table 7, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 490
- f_number: 4.07
- half_field_deg: 1.27
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus including the same". It has 19 elements and one aspheric surface. The focal length is 490
mm at f/4.07, with a half field of 1.27 degrees.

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
- Half field: 1.27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.403 | 15.77 | 1.497 / 81.54 | element 1 |
| 2 | 46599.85 | 3.07 | air |  |
| 3 | 100.225 | 17.41 | 1.43875 / 94.66 | element 2 |
| 4 | 268.381 | 16.7 | air |  |
| 5 | 143.05 | 5.05 | 1.7725 / 49.6 | element 3 |
| 6 | 65.168 | 15.77 | 1.43875 / 94.66 | element 4 |
| 7 | 157.327 | 5.12 | air |  |
| 8 | 135.151 | 14.85 | 1.43875 / 94.66 | element 5 |
| 9 | -218.317 | 4.1 | 1.6968 / 55.53 | element 6 |
| 10 | 439.8 | 73.27 | air | asphere |
| 11 | 197.209 | 6.15 | 1.6398 / 34.46 | element 7 |
| 12 | -86.596 | 2.56 | 1.91082 / 35.25 | element 8 |
| 13 | -636.111 | 3.38 | air |  |
| 14 | infinity | 17.92 | air | stop |
| 15 | 358.427 | 2.25 | 1.8081 / 22.76 | element 9 |
| 16 | -89.251 | 0.92 | 1.7725 / 49.6 | element 10 |
| 17 | 37.508 | 24.79 | air |  |
| 18 | 41.374 | 1.02 | 1.85478 / 24.8 | element 11 |
| 19 | 28.58 | 5.12 | 1.52249 / 59.84 | element 12 |
| 20 | -125.525 | 3.69 | air |  |
| 21 | 78.814 | 3.18 | 1.8081 / 22.76 | element 13 |
| 22 | -74.237 | 0.92 | 1.6779 / 55.34 | element 14 |
| 23 | 21.407 | 5.03 | air |  |
| 24 | -34.836 | 0.92 | 1.7725 / 49.6 | element 15 |
| 25 | 712.849 | 3.38 | air |  |
| 26 | 44.044 | 6.86 | 1.673 / 38.15 | element 16 |
| 27 | -35.953 | 2.25 | 1.94595 / 17.98 | element 17 |
| 28 | -68.568 | 10.55 | air |  |
| 29 | 106.705 | 6.66 | 1.72825 / 28.46 | element 18 |
| 30 | -28.312 | 2.36 | 1.92286 / 20.88 | element 19 |
| 31 | -97.698 | 36.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -2.11617E-08 | -3.3173E-12 | -4.83617E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 490 | mm | 1.96 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
