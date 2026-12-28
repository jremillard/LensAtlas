# Zoom lens, 9 elements, 3.53 to 12.36 mm, f/1.94 to 3.24

- lens: US10809505B2/example-18
- source: US10809505B2
- example: Example 18, TABLE-US-00018 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.53 to 12.36
- f_number: 1.94 to 3.24
- half_field_deg: 69.73 to 17.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 6 aspheric surfaces. The focal length is 3.53 to 12.36 mm at f/1.94 to
3.24, with a half field of 69.73 to 17.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.53 | 1.94 | 69.73 | 21.22 | 4.03 | 3.67 |
| 2 | 6.6 | 2.43 | 32.585 | 8.65 | 7.6 | 4.3 |
| 3 | 12.36 | 3.24 | 17.175 | 1.3 | 15.35 | 3.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.752 | 1.2 | 1.816 / 46.62 | element 1 |
| 2 | 8.88 | 6.33 | air |  |
| 3 | -99.283 | 1 | 1.6516 / 58.55 | element 2 |
| 4 | 13.186 | 1.5 | air |  |
| 5 | 14.337 | 2.5 | 1.89286 / 20.36 | element 3 |
| 6 | 43.032 | 3 | air |  |
| 7 | -33.316 | 0.9 | 1.72916 / 54.68 | element 4 |
| 8 | -896.864 | d8 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 9.243 | 2.98 | 1.7432 / 49.34 | element 5, asphere |
| 11 | -39.408 | 0.92 | air | asphere |
| 12 | 20.889 | 0.8 | 2.001 / 29.13 | element 6 |
| 13 | 6.495 | 3.93 | 1.43875 / 94.66 | element 7 |
| 14 | -12.904 | d14 | air |  |
| 15 | -21.247 | 0.8 | 1.53071 / 55.69 | element 8, asphere |
| 16 | 8.282 | d16 | air | asphere |
| 17 | 8.85 | 2.36 | 1.53071 / 55.69 | element 9, asphere |
| 18 | -13.548 | 1.5 | air | asphere |
| 19 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.51 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0.198 | -1.49825E-04 | -7.81709E-07 | 8.64503E-10 |
| 11 | 0 | 1.84136E-04 | -1.03936E-06 | 2.53756E-08 |
| 15 | 0 | -6.88584E-04 | 3.18227E-05 | 0 |
| 16 | 0 | -1.24019E-03 | 2.35653E-05 | 0 |
| 17 | 0 | 4.80194E-04 | -9.17362E-06 | 0 |
| 18 | 0 | 1.73787E-03 | -2.06705E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.53 | mm | 0.0141 | printed | TABLE-US-00018 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 69.73 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 6.6 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_3 | focal length | position 3 | 12.36 | mm | 0.0494 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
