# Zoom lens, 4 elements, 5.41072 to 16.01169 mm, f/2.8455 to 4.5

- lens: US7212242B2/example-3
- source: US7212242B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.41072 to 16.01169
- f_number: 2.8455 to 4.5
- half_field_deg: 31.535 to 11.715
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 4
elements and 7 aspheric surfaces. The focal length is 5.41072 to 16.01169 mm at f/2.8455 to 4.5,
with a half field of 31.535 to 11.715 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 5.41072 | 2.8455 | 31.535 | 19.41025 | 6.59089 |
| 2 | 7.95613 | 3.2387 | 22.65 | 10.42151 | 8.30259 |
| 3 | 16.01169 | 4.5 | 11.715 | 0.80861 | 13.6945 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.7196 | 1.2 | 1.788 / 47.37 | element 1, asphere |
| 2 | 6.6378 | 3.0972 | air | asphere |
| 3 | 10.9897 | 1.2062 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 18.4564 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 5.1898 | 3.8593 | 1.6935 / 53.21 | element 3, asphere |
| 7 | -9.7019 | 0 | air | asphere |
| 8 | -104700 | 0.8 | 1.80518 / 25.42 | element 4 |
| 9 | 5.8643 | d9 | air | asphere |
| 10 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.8 | air |  |
| 12 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.6231E-04 | -9.309E-06 | 5.9496E-08 |
| 2 | 0 | 2.2771E-04 | -2.1739E-06 | -3.959E-07 |
| 3 | 0 | -7.1846E-04 | -1.2111E-05 | -2.4843E-07 |
| 4 | 0 | -7.1646E-04 | -1.4283E-05 | -4.2107E-08 |
| 6 | 0 | -6.7488E-04 | -1.4547E-05 | -8.4502E-06 |
| 7 | 0 | -1.2345E-03 | -2.0213E-05 | -4.5953E-09 |
| 9 | 0 | 3.6259E-03 | 2.3086E-04 | 2.6515E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.41072 | mm | 0.0216 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 7.95613 | mm | 0.0318 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 16.01169 | mm | 0.064 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
