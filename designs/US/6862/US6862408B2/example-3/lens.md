# Zoom lens, 9 elements, 4.452 to 12.92 mm, f/2.82 to 4.5

- lens: US6862408B2/example-3
- source: US6862408B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.452 to 12.92
- f_number: 2.82 to 4.5
- half_field_deg: 37.9 to 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 9 elements and 3
aspheric surfaces. The focal length is 4.452 to 12.92 mm at f/2.82 to 4.5, with a half field of 37.9
to 14.1 degrees. The table gives 3 positions.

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
| 1 | 4.452 | 2.82 | 37.9 | 21.86 | 1 | 0.73 |
| 2 | 6.795 | 3.25 | 26.2 | 10.93 | 1.28 | 3.21 |
| 3 | 12.92 | 4.5 | 14.1 | 1.7 | 5.88 | 7.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 170.13 | 1 | 1.72916 / 54.68 | element 1 |
| 2 | 23.771 | 1.25 | air |  |
| 3 | 48.101 | 1 | 1.7859 / 44.2 | element 2 |
| 4 | 6.85 | 3 | air | asphere |
| 5 | 15.108 | 2.39 | 1.84666 / 23.78 | element 3 |
| 6 | 75.289 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 22.807 | 1.43 | 1.7725 / 49.6 | element 4, asphere |
| 9 | -38.276 | 0.1 | air |  |
| 10 | 6.259 | 3.21 | 1.7859 / 44.2 | element 5 |
| 11 | 101748.729 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | 4.406 | 1.67 | air |  |
| 13 | -244.579 | 1.24 | 1.48749 / 70.23 | element 7 |
| 14 | -21.974 | d14 | air |  |
| 15 | 25 | 1.31 | 1.48749 / 70.23 | element 8 |
| 16 | -200 | d16 | air |  |
| 17 | -472.65 | 2.56 | 1.48749 / 70.23 | element 9, asphere |
| 18 | -8.225 | 1 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.52 | -1.7115E-04 | -9.18982E-07 | -1.90211E-10 | -2.10007E-10 |
| 8 | 0 | -6.24211E-05 | -1.75655E-07 | -3.26422E-08 | 1.13753E-09 |
| 17 | 0 | -7.31548E-04 | 2.8503E-07 | 2.75107E-13 | 2.53692E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.452 | mm | 0.0178 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 6.795 | mm | 0.0272 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 12.92 | mm | 0.0517 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
