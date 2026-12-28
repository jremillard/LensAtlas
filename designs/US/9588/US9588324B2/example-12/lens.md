# Zoom lens, 9 elements, 14.75 to 41.59 mm, f/3.6 to 5.8

- lens: US9588324B2/example-12
- source: US9588324B2
- example: Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.75 to 41.59
- f_number: 3.6 to 5.8
- half_field_deg: 40.52 to 14.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 6 aspheric surfaces. The focal length is 14.75 to 41.59 mm at f/3.6 to
5.8, with a half field of 40.52 to 14.79 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 14.75 | 3.6 | 40.515 | 0.7 | 12.99 | 5.69 | 2.58 |
| 2 | 24.77 | 4.8 | 24.475 | 4.2 | 8.06 | 1.81 | 13.92 |
| 3 | 41.59 | 5.8 | 14.795 | 10.46 | 0.7 | 1.88 | 23.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.828 | 0.8 | 1.85026 / 32.27 | element 1 |
| 2 | 40.397 | 3 | 1.497 / 81.54 | element 2 |
| 3 | 131.245 | d3 | air |  |
| 4 | -1143.65 | 1 | 1.72903 / 54.04 | element 3 |
| 5 | 12.308 | 4.13 | air |  |
| 6 | 14.638 | 2.28 | 1.63493 / 23.9 | element 4 |
| 7 | 23.825 | d7 | air |  |
| 8 | 10.979 | 3.35 | 1.7432 / 49.34 | element 5, asphere |
| 9 | 140.486 | 1 | air | asphere |
| 10 | infinity | 1 | air | stop |
| 11 | 36.575 | 0.8 | 1.90366 / 31.32 | element 6 |
| 12 | 7.739 | 4.11 | 1.497 / 81.61 | element 7 |
| 13 | -11.792 | d13 | air |  |
| 14 | -20.401 | 2.58 | 1.63493 / 23.9 | element 8, asphere |
| 15 | -11.697 | 2.5 | air | asphere |
| 16 | -8.584 | 1 | 1.53071 / 55.69 | element 9, asphere |
| 17 | 40.689 | d17 | air | asphere |
| 18 | infinity | 3 | 1.51633 / 64.14 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -2.69474E-05 | 1.34978E-07 | 0 |
| 9 | 0.225 | 1.34693E-04 | 8.09853E-07 | 0 |
| 14 | 0 | 9.07844E-05 | 1.71338E-06 | 0 |
| 15 | 0 | 1.53936E-04 | -1.18712E-06 | -2.23432E-09 |
| 16 | 0 | 8.2256E-06 | -3.19814E-06 | 0 |
| 17 | 0 | -1.39032E-04 | 8.36251E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.75 | mm | 0.059 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.515 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 24.77 | mm | 0.0991 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 41.59 | mm | 0.166 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
