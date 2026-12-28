# Zoom lens, 6 elements, 4.47 to 25.23 mm, f/3.4 to 6.48

- lens: USRE47204E/example-1
- source: USRE47204E
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.47 to 25.23
- f_number: 3.4 to 6.48
- half_field_deg: 44.54 to 8.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 7 aspheric surfaces. The focal length is 4.47 to 25.23 mm at f/3.4
to 6.48, with a half field of 44.54 to 8.45 degrees. The table gives 3 positions.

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
| 1 | 4.47 | 3.4 | 44.54 | 16.58 | 3.5 | 2.76 |
| 2 | 11.14 | 5.38 | 18.675 | 5.04 | 10 | 3.15 |
| 3 | 25.23 | 6.48 | 8.445 | 0.65 | 25.15 | 4.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7122.92 | 0.72 | 1.75501 / 51.16 | element 1, asphere |
| 2 | 5.291 | 1.5 | air | asphere |
| 3 | 8.052 | 1.9 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 21.294 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 5.461 | 1.6 | 1.58313 / 59.38 | element 3, asphere |
| 7 | -18.422 | 0.1 | air | asphere |
| 8 | 4.937 | 1.62 | 1.58313 / 59.38 | element 4 |
| 9 | infinity | 0.4 | 1.68893 / 31.07 | element 5 |
| 10 | 3.025 | d10 | air |  |
| 11 | -135.353 | 1.71 | 1.53071 / 55.69 | element 6 |
| 12 | -8.875 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -7.56463E-05 | 1.64335E-07 | 0 |
| 2 | -0.472 | -4.34852E-04 | -5.25042E-06 | 4.37829E-08 |
| 3 | 0 | -8.08439E-04 | 0 | 0 |
| 4 | 0 | -6.77017E-04 | 9.77125E-06 | -2.32429E-07 |
| 6 | 0 | -5.55658E-04 | -4.95073E-06 | -4.37392E-07 |
| 7 | 0.714 | 4.15474E-04 | -4.57921E-06 | 0 |
| 12 | 0 | 6.86055E-04 | -1.83831E-05 | 3.46737E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.47 | mm | 0.0179 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.14 | mm | 0.0446 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 25.23 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
