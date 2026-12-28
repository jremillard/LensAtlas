# Zoom lens, 11 elements, 6.05 to 18.74 mm, f/1.85 to 2.45

- lens: US8325423B2/example-5
- source: US8325423B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.05 to 18.74
- f_number: 1.85 to 2.45
- half_field_deg: 38.99 to 13.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 11 elements and 6 aspheric surfaces. The focal length is 6.05 to 18.74 mm at
f/1.85 to 2.45, with a half field of 38.99 to 13.72 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 6.05 | 1.85 | 38.995 | 0.85 | 21.1 | 4.43 | 3.66 |
| 2 | 12.7 | 2.2 | 19.9 | 7.94 | 6.57 | 7.4 | 5.5 |
| 3 | 23.48 | 2.64 | 10.87 | 16.1 | 1.91 | 13.88 | 3.99 |
| 4 | 8.21 | 1.96 | 29.715 | 3.52 | 13.58 | 4.94 | 4.69 |
| 5 | 18.74 | 2.45 | 13.72 | 12.82 | 2.68 | 10.64 | 5.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.479 | 1 | 1.94595 / 17.98 | element 1 |
| 2 | 24.92 | 3.63 | 1.816 / 46.62 | element 2 |
| 3 | 181.444 | d3 | air |  |
| 4 | 82.126 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 8.608 | 3.75 | air |  |
| 6 | -461.718 | 0.8 | 1.58313 / 59.38 | element 4, asphere |
| 7 | 14.319 | 2.8 | air | asphere |
| 8 | 25.709 | 1.61 | 1.92286 / 20.88 | element 5 |
| 9 | 444.29 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 11.65 | 2.65 | 1.7432 / 49.34 | element 6, asphere |
| 12 | -64.594 | 0 | air | asphere |
| 13 | infinity | 0.1 | air |  |
| 14 | 7.535 | 2.52 | 1.497 / 81.54 | element 7 |
| 15 | 18.245 | 0.6 | 1.7552 / 27.51 | element 8 |
| 16 | 5.784 | 2.09 | air |  |
| 17 | -26.961 | 0.59 | 1.84666 / 23.78 | element 9 |
| 18 | 75.476 | 1.92 | 1.497 / 81.54 | element 10 |
| 19 | -10.082 | d19 | air | asphere |
| 20 | 12.332 | 2.3 | 1.58313 / 59.38 | element 11, asphere |
| 21 | 49.198 | d21 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.34305E-04 | -3.35475E-08 | 2.12158E-08 | -3.98495E-10 |
| 7 | 0 | -2.72863E-04 | 1.41606E-08 | 7.26216E-09 | -2.57845E-10 |
| 11 | 0 | -2.26557E-05 | 3.87409E-08 | 0 | 0 |
| 12 | 0 | 1.03062E-04 | 0 | 0 | 0 |
| 19 | 0 | 1.10738E-04 | 1.58748E-07 | 0 | 0 |
| 20 | 0 | 4.4325E-06 | 1.78804E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05 | mm | 0.0242 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 12.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 23.48 | mm | 0.0939 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 8.21 | mm | 0.0328 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 18.74 | mm | 0.075 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
