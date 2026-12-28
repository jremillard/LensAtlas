# Zoom lens, 7 elements, 15 to 43.2 mm, f/3.88 to 6.83

- lens: US8446512B2/example-5
- source: US8446512B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15 to 43.2
- f_number: 3.88 to 6.83
- half_field_deg: 39.99 to 14.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 7 elements and 3 aspheric surfaces. The focal
length is 15 to 43.2 mm at f/3.88 to 6.83, with a half field of 39.99 to 14.35 degrees. The table
gives 3 positions.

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
| 1 | 15 | 3.88 | 39.995 | 26.33 | 2.38 | 6.14 |
| 2 | 31.5 | 5.6 | 19.43 | 6.78 | 10.52 | 12.57 |
| 3 | 43.2 | 6.83 | 14.35 | 2 | 15.55 | 17.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1364.48 | 1 | 1.7432 / 49.34 | element 1 |
| 2 | 12.109 | 4.34 | air | asphere |
| 3 | 19.946 | 2.79 | 1.8081 / 22.76 | element 2 |
| 4 | 40 | d4 | air |  |
| 5 | infinity | 1.18 | air | stop |
| 6 | 9.255 | 2.9 | 1.8061 / 40.92 | element 3 |
| 7 | 84.927 | 1.37 | 1.7552 / 27.51 | element 4 |
| 8 | 6.912 | 0.37 | air |  |
| 9 | 7.518 | 4.39 | 1.52542 / 55.78 | element 5 |
| 10 | 43.935 | d10 | air | asphere |
| 11 | 271.958 | 1 | 1.52542 / 55.78 | element 6 |
| 12 | 27.27 | d12 | air | asphere |
| 13 | 144.46 | 4.5 | 1.51633 / 64.14 | element 7 |
| 14 | -27.024 | 12.64 | air |  |
| 15 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 16 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.447 | -8.16356E-06 | -1.43419E-08 | -3.50802E-10 | 0 |
| 10 | 0 | 3.33768E-04 | 3.18128E-06 | 5.43295E-08 | 2.44257E-09 |
| 12 | 0 | 4.04315E-05 | -2.89519E-07 | 2.58942E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 31.5 | mm | 0.126 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 43.2 | mm | 0.173 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
