# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-4-lens-table-26
- source: US7206143B2
- example: Example 4 lens table 26, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
is 4.7 mm, with a half field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8735 | 0.6993 | 1.6516 / 58.55 | element 1 |
| 2 | -30.6267 | 0.2 | air |  |
| 3 | infinity | 0.4494 | air | stop |
| 4 | -4.3919 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 13.84 | 0.2291 | air | asphere |
| 6 | -6.2424 | 0.8024 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -2.1432 | 0.202 | air | asphere |
| 8 | 2.4555 | 1.1643 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 2.1552 | 1.7537 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 17.7957 | -0.027562 | 0.018632 | 0.005417 |
| 5 | 0 | -0.0009278 | -0.032718 | -0.0069954 |
| 6 | 0 | 0.12433 | -0.05853 | 0.0064773 |
| 7 | -0.6326 | 0.0021163 | 0.022047 | -0.00045548 |
| 8 | -10.2521 | -0.021092 | -0.0071098 | 0.0019136 |
| 9 | -5.5619 | -0.025049 | -0.00022085 | 0.0001948 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 4 lens table 26 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
