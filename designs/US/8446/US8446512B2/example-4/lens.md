# Zoom lens, 7 elements, 14.28 to 41.13 mm, f/3.83 to 6.83

- lens: US8446512B2/example-4
- source: US8446512B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 41.13
- f_number: 3.83 to 6.83
- half_field_deg: 41.9 to 14.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 7 elements and 3 aspheric surfaces. The focal
length is 14.28 to 41.13 mm at f/3.83 to 6.83, with a half field of 41.9 to 14.89 degrees. The table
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

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.83 | 41.9 | 23.09 | 3.22 | 6.94 |
| 2 | 29.99 | 5.64 | 20.26 | 7.47 | 9.69 | 14.35 |
| 3 | 41.13 | 6.83 | 14.89 | 3.19 | 14.78 | 17.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35 | 1 | 1.816 / 46.62 | element 1 |
| 2 | 11.697 | 4.5 | air |  |
| 3 | -43.354 | 1 | 1.741 / 52.64 | element 2 |
| 4 | 50.433 | 0.3 | air |  |
| 5 | 22.683 | 2.7 | 1.84666 / 23.78 | element 3 |
| 6 | 134.218 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 9.305 | 5 | 1.59201 / 67.02 | element 4, asphere |
| 9 | -36.634 | 0.3 | air |  |
| 10 | 19.483 | 1.82 | 2.00178 / 19.32 | element 5 |
| 11 | 11.362 | d11 | air | asphere |
| 12 | -514.099 | 1 | 1.52542 / 55.78 | element 6 |
| 13 | 19.085 | d13 | air | asphere |
| 14 | -197.75 | 3.71 | 1.7432 / 49.34 | element 7 |
| 15 | -26.474 | 12.64 | air |  |
| 16 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 17 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -0.642 | 5.60665E-05 | 0 |
| 11 | 2.252 | 3.67221E-05 | 7.06337E-07 |
| 13 | 0 | 4.98525E-05 | -5.04103E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 29.99 | mm | 0.12 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 41.13 | mm | 0.165 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
