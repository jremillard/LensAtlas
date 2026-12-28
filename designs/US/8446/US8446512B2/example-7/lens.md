# Zoom lens, 8 elements, 14.28 to 41.13 mm, f/3.82 to 6.6

- lens: US8446512B2/example-7
- source: US8446512B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 41.13
- f_number: 3.82 to 6.6
- half_field_deg: 41.9 to 14.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 8 elements and 2 aspheric surfaces. The focal
length is 14.28 to 41.13 mm at f/3.82 to 6.6, with a half field of 41.9 to 14.89 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.82 | 41.9 | 23.99 | 2 | 5.48 |
| 2 | 29.99 | 5.48 | 20.26 | 6.62 | 8.1 | 13.26 |
| 3 | 41.13 | 6.6 | 14.89 | 2 | 12.6 | 16.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35 | 1 | 1.83481 / 42.71 | element 1 |
| 2 | 12.992 | 5.01 | air |  |
| 3 | -74.501 | 1 | 1.52249 / 59.84 | element 2 |
| 4 | 29.977 | 0.3 | air |  |
| 5 | 19.086 | 2.78 | 1.84666 / 23.78 | element 3 |
| 6 | 40 | d6 | air |  |
| 7 | infinity | 1.18 | air | stop |
| 8 | 10.197 | 5 | 1.72342 / 37.95 | element 4 |
| 9 | -20 | 1.39 | 1.7552 / 27.51 | element 5 |
| 10 | 8.061 | 0.4 | air |  |
| 11 | 9.259 | 3.32 | 1.7432 / 49.34 | element 6 |
| 12 | 102.147 | d12 | air | asphere |
| 13 | 211.86 | 1 | 1.52542 / 55.78 | element 7 |
| 14 | 17.188 | d14 | air | asphere |
| 15 | 159.342 | 4.85 | 1.51633 / 64.14 | element 8 |
| 16 | -23.456 | 12.64 | air |  |
| 17 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 1.9634E-04 | 4.78249E-07 | 1.00676E-07 | -1.9093E-09 |
| 14 | 1.379 | 6.64542E-06 | -5.1995E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 29.99 | mm | 0.12 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 41.13 | mm | 0.165 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
