# Zoom lens, 18 elements, 25 to 488.41 mm, f/2.8

- lens: US9535237B2/example-2
- source: US9535237B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25 to 488.41
- f_number: 2.8 to 5.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 3 aspheric surfaces. The focal length is 25 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d8 | d16 | d19 |
|---|---|---|---|---|---|
| 1 | 25 | 2.8 | 0.1 | 119.62 | 74.13 |
| 2 | 124.83 | 2.8 | 118.29 | 1.01 | 74.55 |
| 3 | 488.41 | 5.3 | 157.01 | 35.87 | 0.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.99 | 12.04 | 1.487 / 70.2 | element 1 |
| 2 | -5321.7 | 0.15 | air |  |
| 3 | 156.62 | 0.9 | 1.697 / 55.5 | element 2 |
| 4 | 79.28 | 16.28 | 1.439 / 94.9 | element 3 |
| 5 | 1353.19 | 3.83 | air |  |
| 6 | -385.5 | 0.9 | 1.516 / 64.1 | element 4 |
| 7 | 124.15 | 12.13 | 1.439 / 94.9 | element 5 |
| 8 | -457.55 | d8 | air |  |
| 9 | 95.89 | 2.66 | 1.883 / 40.8 | element 6 |
| 10 | 45.06 | 2.85 | air |  |
| 11 | 81.36 | 0.9 | 1.497 / 81.5 | element 7 |
| 12 | 32.85 | 15 | 1.801 / 35 | element 8 |
| 13 | 74.08 | 4.95 | air |  |
| 14 | -71.66 | 0.9 | 1.497 / 81.5 | element 9 |
| 15 | 31.33 | 5.62 | 1.487 / 70.2 | element 10 |
| 16 | 171.83 | d16 | air |  |
| 17 | -87.66 | 0.9 | 1.439 / 94.9 | element 11, asphere |
| 18 | 24.74 | 2.72 | 1.516 / 64.1 | element 12 |
| 19 | 67.58 | d19 | air |  |
| 20 | infinity | 0.1 | air | stop |
| 21 | 44.1 | 9.73 | 1.439 / 94.9 | element 13, asphere |
| 22 | -30.82 | 0.9 | 1.613 / 58.7 | element 14 |
| 23 | -92.84 | 0.1 | air |  |
| 24 | 40.34 | 7 | 1.439 / 94.9 | element 15 |
| 25 | -64.31 | 3.4 | air |  |
| 26 | 54.14 | 3.18 | 1.497 / 81.5 | element 16 |
| 27 | -192.9 | 0.9 | 1.652 / 58.6 | element 17 |
| 28 | 43.9 | 3.42 | air |  |
| 29 | -49.62 | 29.2 | 1.487 / 70.2 | element 18 |
| 30 | -287.98 | 11 | air | asphere |
| 31 | infinity | 33 | 1.608589 / 46.4 |  |
| 32 | infinity | 13.2 | 1.517 / 64.2 |  |
| 33 | infinity | 8.27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -3.03E-07 | -2.16E-10 | -1.78E-12 | -4.13E-14 |
| 21 | 0 | -1.62E-06 | -8.04E-10 | 7.05E-13 | -3.55E-15 |
| 30 | 0 | 1.08E-05 | -3.12E-09 | 1.43E-10 | -5.97E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Focal lengths 111.8 mm (position 2) and 499.9 mm (position 3), see the notes.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 25, 111.8 and 499.9 mm for the three positions, the same numbers as for its
  Example 1. The table gives 124.8 and 488.4 mm at positions 2 and 3; the table above holds these
  calculated values. The image stays at the same place at all three positions, so the spaces are
  right and the printed focal lengths are probably copied from Example 1.
- The lens is made for infrared light from 1050 to 1700 nm. The indices are those of the d line.
