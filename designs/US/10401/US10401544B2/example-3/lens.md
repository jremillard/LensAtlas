# Camera lens, 11 elements, 36 mm, f/1.45

- lens: US10401544B2/example-3
- source: US10401544B2
- example: Example 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36
- f_number: 1.45
- half_field_deg: 20.78
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -0.5

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus
including the same". It has 11 elements and one aspheric surface. The focal length is 36 mm at
f/1.45, with a half field of 20.78 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d7 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 1.45 | 20.78 | infinity | 0 | 4.6 | 0.8 |
| 2 | not given | not given | not given | 155.2 | -0.25 | 7.33 | 11.86 |
| 3 | not given | not given | not given | 80.47 | -0.5 | 5.9 | 23.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.433 | 2.83 | 1.72916 / 54.7 | element 1 |
| 2 | 281.196 | 0.15 | air |  |
| 3 | 18.518 | 4.27 | 1.497 / 81.5 | element 2 |
| 4 | 42.242 | 0.17 | air |  |
| 5 | 42.828 | 1.18 | 1.51742 / 52.4 | element 3 |
| 6 | 14.224 | 5.52 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -18.831 | 1.08 | 1.72047 / 34.7 | element 4 |
| 9 | 21.511 | 6.53 | 1.804 / 46.6 | element 5 |
| 10 | -23.161 | 2.06 | air |  |
| 11 | -17.544 | 1.28 | 1.69895 / 30.1 | element 6 |
| 12 | 46.103 | 1.27 | 1.63429 / 23.3 | element 7 |
| 13 | -3465.813 | 3.56 | 1.83481 / 42.7 | element 8 |
| 14 | -26.089 | 0.15 | air |  |
| 15 | 131.72 | 2.63 | 1.804 / 46.6 | element 9, asphere |
| 16 | -55.435 | d16 | air |  |
| 17 | 35.765 | 4.64 | 1.58313 / 59.4 | element 10 |
| 18 | -56.187 | 2.11 | air |  |
| 19 | -42.552 | 1.15 | 1.56732 / 42.8 | element 11 |
| 20 | 34.975 | 17.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 0 | -3.48818E-06 | 4.64092E-08 | -5.55436E-10 | 3.41931E-12 | -8.48042E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distances of positions 2 and 3 are calculated so that the image stays in its plane. The
  printed magnifications (0.25 and 0.5) follow from them.
