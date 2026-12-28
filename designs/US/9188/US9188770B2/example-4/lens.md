# Zoom lens, 11 elements, 5.23 to 62.92 mm, f/2.85

- lens: US9188770B2/example-4
- source: US9188770B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.23 to 62.92
- f_number: 2.85
- half_field_deg: 41.44 to 4.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 6 aspheric surfaces. The focal length is 5.23 to 62.92 mm at
f/2.85, with a half field of 41.44 to 4.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.23 | 2.85 | 41.44 | 0.3 | 37.01 | 2.01 | 2.96 | 4.47 |
| 2 | 18.12 | 2.85 | 13.625 | 16.56 | 12.75 | 5.11 | 5.25 | 3.29 |
| 3 | 62.92 | 2.85 | 4.04 | 31.09 | 1.65 | 7.54 | 8.42 | 0.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.506 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 23.303 | 6 | 1.497 / 81.54 | element 2 |
| 3 | -204.148 | d3 | air | asphere |
| 4 | 756.69 | 0.4 | 1.883 / 40.76 | element 3 |
| 5 | 10.501 | 4.5 | air |  |
| 6 | -32.838 | 0.4 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 28.837 | 0.1 | air |  |
| 8 | 20.002 | 2.1 | 1.94595 / 17.98 | element 5 |
| 9 | 115.191 | d9 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 10.793 | 3.1 | 1.7432 / 49.34 | element 6, asphere |
| 12 | -116.505 | 0.15 | air | asphere |
| 13 | 11.023 | 1.75 | 1.51633 / 64.14 | element 7 |
| 14 | 21.086 | 0.45 | 1.8081 / 22.76 | element 8 |
| 15 | 7.46 | 1.6 | air |  |
| 16 | 14.808 | 2.8 | 1.497 / 81.54 | element 9 |
| 17 | -17.892 | d17 | air |  |
| 18 | -106.972 | 0.45 | 1.51633 / 64.14 | element 10 |
| 19 | 6.455 | d19 | air |  |
| 20 | 27.027 | 3.3 | 1.497 / 81.54 | element 11, asphere |
| 21 | -11.885 | d21 | air | asphere |
| 22 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 3.37875E-06 | -1.49575E-09 |
| 6 | 0 | 1.24551E-05 | 8.70362E-08 |
| 11 | 0 | -4.07065E-05 | 0 |
| 12 | 0 | 1.24748E-04 | 0 |
| 20 | 0 | -1.46734E-04 | 0 |
| 21 | 0 | 8.52527E-05 | -4.72599E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.23 | mm | 0.0209 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 18.12 | mm | 0.0725 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 62.92 | mm | 0.252 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
