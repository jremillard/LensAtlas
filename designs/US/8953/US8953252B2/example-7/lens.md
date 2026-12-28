# Zoom lens, 8 elements, 4.5 to 20.73 mm, f/3.46 to 6.55

- lens: US8953252B2/example-7
- source: US8953252B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.5 to 20.73
- f_number: 3.46 to 6.55
- half_field_deg: 40.05 to 10.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 5 aspheric surfaces. The focal length is 4.5 to 20.73 mm at f/3.46 to
6.55, with a half field of 40.05 to 10.19 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 3.46 | 40.05 | 0.3 | 10.34 | 3.52 | 3.9 |
| 2 | 12.44 | 5.59 | 16.74 | 5.27 | 4.09 | 12.1 | 2.24 |
| 3 | 34.69 | 6.43 | 6.01 | 16.17 | 0.1 | 14.84 | 3 |
| 4 | 7.91 | 4.79 | 26.43 | 0.73 | 6.04 | 9.29 | 2.47 |
| 5 | 20.73 | 6.55 | 10.19 | 10.21 | 2.34 | 15.35 | 1.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.785 | 0.7 | 1.60687 / 27.03 | element 1 |
| 2 | 11.048 | 0.1 | air |  |
| 3 | 11.392 | 2.86 | 1.53071 / 55.69 | element 2 |
| 4 | -147.05 | d4 | air |  |
| 5 | -74.842 | 0.29 | 1.788 / 47.37 | element 3 |
| 6 | 5.148 | 1.6 | air |  |
| 7 | 43.03 | 0.6 | 1.53071 / 55.69 | element 4, asphere |
| 8 | 6.135 | 0.1 | air |  |
| 9 | 6.367 | 1.67 | 1.63493 / 23.9 | element 5 |
| 10 | 35.969 | d10 | air | asphere |
| 11 | infinity | 0.2 | air | stop |
| 12 | 3.262 | 1.38 | 1.58313 / 59.38 | element 6, asphere |
| 13 | -17.027 | 0.1 | air |  |
| 14 | 6.328 | 0.7 | 1.63493 / 23.9 | element 7 |
| 15 | 2.607 | d15 | air | asphere |
| 16 | -139.578 | 1.25 | 1.53071 / 55.69 | element 8 |
| 17 | -9.547 | d17 | air | asphere |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.4 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -1.36646E-04 | -1.19412E-07 | 9.10502E-07 |
| 10 | 0 | -6.64177E-04 | 0 | 0 |
| 12 | 0 | -2.47291E-03 | -3.21799E-04 | 0 |
| 15 | 0 | 2.16273E-03 | 0 | 0 |
| 17 | 0 | 6.25013E-04 | -1.35133E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 12.44 | mm | 0.0498 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 34.69 | mm | 0.139 | printed | TABLE-US-00007 or the text next to it |
| f_4 | focal length | position 4 | 7.91 | mm | 0.0316 | printed | TABLE-US-00007 or the text next to it |
| f_5 | focal length | position 5 | 20.73 | mm | 0.0829 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
