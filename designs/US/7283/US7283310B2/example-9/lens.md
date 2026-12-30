# Zoom lens, 10 elements, 7.68 to 37.44 mm, f/2.8 to 4.22

- lens: US7283310B2/example-9
- source: US7283310B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.68 to 37.44
- f_number: 2.8 to 4.22
- half_field_deg: 30.96 to 6.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and imaging system incorporating it".
It has 10 elements and 2 aspheric surfaces. The focal length is 7.68 to 37.44 mm at f/2.8 to 4.22,
with a half field of 30.96 to 6.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7.68 | 2.8 | 30.96 | 0.8 | 23.29 | 7.67 | 1.56 |
| 2 | 17 | 3.16 | 14.15 | 14.6 | 9.33 | 8.18 | 4.11 |
| 3 | 37.44 | 4.22 | 6.49 | 24.11 | 1.5 | 16.13 | 3.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.354 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 29.847 | 3.71 | 1.72916 / 54.68 | element 2 |
| 3 | -435.042 | d3 | air |  |
| 4 | 132.877 | 0.85 | 1.883 / 40.76 | element 3 |
| 5 | 9.672 | 2 | air |  |
| 6 | 44.5 | 0.8 | 1.72916 / 54.68 | element 4 |
| 7 | 15.195 | 1.2 | air |  |
| 8 | 12.581 | 2.2 | 1.84666 / 23.78 | element 5 |
| 9 | 30.232 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 8.374 | 2.3 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -50.76 | 0.1 | air | asphere |
| 13 | 6.725 | 2.5 | 1.497 / 81.54 | element 7 |
| 14 | 13.421 | 0.01 | 1.56384 / 60.67 | element 8 |
| 15 | 13.421 | 0.8 | 1.84666 / 23.78 | element 9 |
| 16 | 4.3 | d16 | air |  |
| 17 | 13.192 | 2.25 | 1.51823 / 58.9 | element 10 |
| 18 | -135.47 | d18 | air |  |
| 19 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.6 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.94 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -1.4817 | 0.00017947 | 2.4308e-06 | -2.1403e-08 |
| 12 | -16.8224 | 8.3493e-05 | 2.4324e-06 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.68 | mm | 0.0307 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.5 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 37.44 | mm | 0.15 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
