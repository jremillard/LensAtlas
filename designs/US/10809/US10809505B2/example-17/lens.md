# Zoom lens, 9 elements, 3.53 to 12.35 mm, f/1.65 to 2.51

- lens: US10809505B2/example-17
- source: US10809505B2
- example: Example 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.53 to 12.35
- f_number: 1.65 to 2.51
- half_field_deg: 68.06 to 17.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 6 aspheric surfaces. The focal length is 3.53 to 12.35 mm at f/1.65 to
2.51, with a half field of 68.06 to 17.18 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.53 | 1.65 | 68.055 | 28.97 | 2.2 | 3.71 |
| 2 | 6.6 | 1.98 | 32.585 | 11.94 | 5.14 | 4.61 |
| 3 | 12.35 | 2.51 | 17.175 | 1.8 | 12.55 | 3.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.096 | 1.2 | 1.816 / 46.62 | element 1 |
| 2 | 8.647 | 7.43 | air |  |
| 3 | -24.656 | 1 | 1.6516 / 58.55 | element 2 |
| 4 | 23.886 | 1.5 | air |  |
| 5 | 21.753 | 2.5 | 1.89286 / 20.36 | element 3 |
| 6 | 66.058 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 10.714 | 3.49 | 1.7432 / 49.34 | element 4, asphere |
| 9 | -33.29 | 1.77 | air | asphere |
| 10 | 43.748 | 0.8 | 2.001 / 29.13 | element 5 |
| 11 | 7.777 | 4.36 | 1.43875 / 94.66 | element 6 |
| 12 | -16.171 | 0.5 | air |  |
| 13 | 112.239 | 1.4 | 1.497 / 81.61 | element 7 |
| 14 | -24.059 | d14 | air |  |
| 15 | -48.489 | 0.8 | 1.53071 / 55.69 | element 8, asphere |
| 16 | 12.93 | d16 | air | asphere |
| 17 | 156.323 | 1.5 | 1.53071 / 55.69 | element 9, asphere |
| 18 | -11.015 | 1.5 | air | asphere |
| 19 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.51 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -0.018 | -8.48629E-05 | -1.71721E-07 | -1.97461E-09 |
| 9 | 0 | 1.33316E-04 | -6.84529E-07 | 3.67882E-09 |
| 15 | 0 | -4.74867E-04 | 1.57328E-05 | 0 |
| 16 | 0 | -6.73925E-04 | 6.95273E-06 | 0 |
| 17 | 0 | 1.23354E-03 | -3.93936E-05 | 0 |
| 18 | 0 | 2.38248E-03 | -3.43955E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.53 | mm | 0.0141 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 68.055 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 6.6 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 12.35 | mm | 0.0494 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
