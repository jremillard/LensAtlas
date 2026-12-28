# Zoom lens, 7 elements, 4.72 to 27.31 mm, f/3.44 to 6.72

- lens: USRE47204E/example-3
- source: USRE47204E
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.72 to 27.31
- f_number: 3.44 to 6.72
- half_field_deg: 43.41 to 7.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 6 aspheric surfaces. The focal length is 4.72 to 27.31 mm at
f/3.44 to 6.72, with a half field of 43.41 to 7.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.72 | 3.44 | 43.415 | 17.52 | 3.8 | 3.22 |
| 2 | 11 | 5.08 | 18.555 | 5.41 | 9.16 | 4.23 |
| 3 | 27.31 | 6.72 | 7.575 | 0.7 | 26.9 | 2.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -191.555 | 0.5 | 1.72916 / 54.68 | element 1 |
| 2 | 6.438 | 1.77 | air |  |
| 3 | 10.607 | 1.71 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 21.971 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 5.593 | 1.63 | 1.58313 / 59.38 | element 3, asphere |
| 7 | -18.379 | 0.1 | air | asphere |
| 8 | 6.991 | 1.26 | 1.8061 / 40.92 | element 4 |
| 9 | 63.116 | 0.56 | 1.74077 / 27.79 | element 5 |
| 10 | 3.586 | d10 | air |  |
| 11 | -55.556 | 1.65 | 1.53071 / 55.69 | element 6 |
| 12 | -10.515 | d12 | air | asphere |
| 13 | -75 | 0.4 | 1.53071 / 55.69 | element 7, asphere |
| 14 | -31.555 | 0.2 | air |  |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.14398E-04 | 2.14045E-06 | 0 | 0 |
| 4 | 0 | -4.15289E-04 | 7.39897E-06 | -2.62628E-07 | 0 |
| 6 | 0 | -8.06031E-04 | -1.73341E-05 | 3.1163E-07 | -3.92018E-08 |
| 7 | 0 | 1.80835E-04 | -1.0294E-05 | 3.02081E-07 | 0 |
| 12 | 0 | 1.30588E-04 | 0 | 0 | 0 |
| 13 | 0 | -1.79123E-03 | 3.08236E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.72 | mm | 0.0189 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 27.31 | mm | 0.109 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
