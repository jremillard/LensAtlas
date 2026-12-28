# Camera lens, 14 elements, 28.6 mm, f/1.45

- lens: US10254509B2/example-2
- source: US10254509B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.6
- f_number: 1.45
- half_field_deg: 36.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Image pickup lens". It has 14 elements and 7
aspheric surfaces. The focal length is 28.6 mm at f/1.45, with a half field of 36.02 degrees.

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
- Half field: 36.025 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.621 | 2 | 1.48749 / 70.23 | element 1 |
| 2 | 23.29 | 8.41 | air |  |
| 3 | 58.53 | 2 | 1.437 / 95.1 | element 2 |
| 4 | 25.251 | 8.62 | air | asphere |
| 5 | 260.705 | 4.07 | 1.92119 / 23.96 | element 3 |
| 6 | -71.36 | 1.5 | 1.59282 / 68.63 | element 4 |
| 7 | -412.61 | 11.9 | air |  |
| 8 | -44.2 | 1.5 | 1.85478 / 24.8 | element 5 |
| 9 | 96.27 | 0.2 | air |  |
| 10 | 46.511 | 10.28 | 1.864 / 40.58 | element 6, asphere |
| 11 | -36.645 | 7.28 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 348.583 | 8.61 | 1.497 / 81.61 | element 7 |
| 14 | -22.531 | 1.5 | 1.85478 / 24.8 | element 8 |
| 15 | 120.618 | 4.11 | air |  |
| 16 | -58.386 | 5.87 | 1.94595 / 17.98 | element 9 |
| 17 | -31.925 | 3.77 | air |  |
| 18 | 32.797 | 12.32 | 1.53071 / 55.69 | element 10, asphere |
| 19 | -55.31 | 2 | air | asphere |
| 20 | -117.622 | 3.25 | 1.437 / 95.1 | element 11, asphere |
| 21 | -44.727 | 0.2 | air | asphere |
| 22 | 39.517 | 1.5 | 1.85478 / 24.8 | element 12 |
| 23 | 22.768 | 10.48 | air |  |
| 24 | -38.744 | 1.5 | 1.63493 / 23.9 | element 13, asphere |
| 25 | -523.512 | 0.2 | air |  |
| 26 | 50.661 | 3.96 | 1.92119 / 23.96 | element 14 |
| 27 | 156.766 | 12.96 | air |  |
| 28 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -8.84326E-06 | -4.08863E-09 | -1.21868E-11 |
| 10 | 0 | -8.07548E-06 | 3.68257E-09 | -6.3879E-13 |
| 18 | 0 | -5.99428E-06 | -3.3044E-09 | -5.72177E-13 |
| 19 | 0 | 6.92125E-07 | -6.28603E-09 | 5.7972E-12 |
| 20 | 0 | 1.31122E-06 | -3.79776E-09 | -8.97321E-12 |
| 21 | 0 | 1.43376E-06 | 7.86969E-09 | -1.68908E-11 |
| 24 | 0 | -1.61088E-05 | -2.42242E-09 | -4.70658E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.6 | mm | 0.114 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.025 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
