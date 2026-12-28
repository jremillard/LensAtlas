# Zoom lens, 11 elements, 4.46 to 53.49 mm, f/3.21 to 6.48

- lens: US8593735B2/example-3
- source: US8593735B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.46 to 53.49
- f_number: 3.21 to 6.48
- half_field_deg: 44.8 to 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 11 elements and 2 aspheric surfaces. The focal length
is 4.46 to 53.49 mm at f/3.21 to 6.48, with a half field of 44.8 to 4.15 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.46 | 3.21 | 44.805 | 0.25 | 10.83 | 2.8 | 3.22 |
| 2 | 13.64 | 5.54 | 15.815 | 6.45 | 5.11 | 11.81 | 2.19 |
| 3 | 53.49 | 6.48 | 4.15 | 19.08 | 0.5 | 15.02 | 2.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.361 | 0.6 | 1.84666 / 23.78 | element 1 |
| 2 | 17.252 | 1.92 | 1.72916 / 54.68 | element 2 |
| 3 | 78.61 | 0.1 | air |  |
| 4 | 27.023 | 1.36 | 1.816 / 46.62 | element 3 |
| 5 | 69.43 | d5 | air |  |
| 6 | 66.914 | 0.3 | 1.883 / 40.76 | element 4 |
| 7 | 5.025 | 2.43 | air |  |
| 8 | -18.682 | 0.3 | 1.816 / 46.62 | element 5 |
| 9 | 11.187 | 1.04 | 1.84666 / 23.78 | element 6 |
| 10 | 24.622 | 0.1 | air |  |
| 11 | 10.341 | 1.14 | 1.92286 / 18.9 | element 7 |
| 12 | 32.001 | d12 | air |  |
| 13 | infinity | -0.2 | air | stop |
| 14 | 3.967 | 1.93 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -19.639 | 0.1 | air |  |
| 16 | 9.443 | 2.2 | 2.10223 / 16.77 | element 9 |
| 17 | 4.128 | d17 | air | asphere |
| 18 | -616.728 | 1.8 | 1.52542 / 55.78 | element 10 |
| 19 | -9.231 | d19 | air |  |
| 20 | -10 | 0.8 | 1.52542 / 55.78 | element 11 |
| 21 | -10 | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -0.689 | 2.51117E-04 | -4.76981E-06 | 0 |
| 17 | 0 | 3.38109E-03 | 3.68615E-04 | 4.46073E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.46 | mm | 0.0178 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 13.64 | mm | 0.0546 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 53.49 | mm | 0.214 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
