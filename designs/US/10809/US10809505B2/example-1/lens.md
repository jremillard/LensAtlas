# Zoom lens, 8 elements, 3.53 to 12.35 mm, f/1.85 to 2.94

- lens: US10809505B2/example-1
- source: US10809505B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.53 to 12.35
- f_number: 1.85 to 2.94
- half_field_deg: 74.03 to 17.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 6 aspheric surfaces. The focal length is 3.53 to 12.35 mm at f/1.85 to
2.94, with a half field of 74.03 to 17.29 degrees. The table gives 3 positions.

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
| 1 | 3.53 | 1.85 | 74.035 | 24.98 | 2.2 | 3.6 |
| 2 | 7.01 | 2.29 | 31.04 | 8.93 | 5.48 | 4.17 |
| 3 | 12.35 | 2.94 | 17.285 | 1.51 | 11.28 | 3.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.244 | 1.2 | 1.816 / 46.62 | element 1 |
| 2 | 9.05 | 6.46 | air |  |
| 3 | -26.934 | 1 | 1.6516 / 58.55 | element 2 |
| 4 | 21.191 | 1.5 | air |  |
| 5 | 20.344 | 2.5 | 1.89286 / 20.36 | element 3 |
| 6 | 65.066 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 8.865 | 3.58 | 1.7432 / 49.34 | element 4, asphere |
| 9 | -37.387 | 0.97 | air | asphere |
| 10 | 21.431 | 0.8 | 2.001 / 29.13 | element 5 |
| 11 | 6.094 | 4.05 | 1.43875 / 94.66 | element 6 |
| 12 | -11.401 | d12 | air |  |
| 13 | -39.154 | 0.8 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 14.001 | d14 | air | asphere |
| 15 | 15.009 | 1.5 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -66.936 | 1.5 | air | asphere |
| 17 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.51 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -0.073 | -1.15189E-04 | 1.85692E-07 | -4.07128E-09 |
| 9 | 0 | 2.30009E-04 | -4.84996E-07 | 2.84944E-09 |
| 13 | 0 | -2.82008E-04 | 2.32231E-05 | 0 |
| 14 | 0 | -7.12837E-04 | 2.19498E-05 | 0 |
| 15 | 0 | -3.52012E-04 | -2.50287E-05 | 0 |
| 16 | 0 | 3.52271E-04 | -4.65822E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.53 | mm | 0.0141 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 74.035 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 7.01 | mm | 0.028 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 12.35 | mm | 0.0494 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
