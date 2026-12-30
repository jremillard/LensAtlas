# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.03 to 4.99

- lens: US7477457B2/example-10
- source: US7477457B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.03 to 4.99
- half_field_deg: 40.105 to 8.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.03 to 4.99, with a half field of 40.105 to 8.88 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.03 | 40.105 | 0.74 | 11.18 | 2.71 | 2.64 |
| 2 | 12.01 | 4.93 | 18.09 | 0.99 | 3.27 | 9.95 | 2.99 |
| 3 | 24.29 | 4.99 | 8.88 | 13.31 | 0.898 | 10.21 | 2.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.929 | 0.81 | 1.94595 / 17.98 | element 1 |
| 2 | 15.886 | 3.02 | 1.83481 / 42.71 | element 2 |
| 3 | 87.11 | d3 | air |  |
| 4 | -603.712 | 0.82 | 1.883 / 40.76 | element 3, asphere |
| 5 | 5.962 | 2.72 | air | asphere |
| 6 | 108.526 | 1.76 | 2.10227 / 17.1 | element 4 |
| 7 | -23.243 | 0.16 | air |  |
| 8 | -17.863 | 0.8 | 1.883 / 40.76 | element 5 |
| 9 | -201.302 | d9 | air | asphere |
| 10 | infinity | 0.1 | air | stop |
| 11 | 5.737 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 12 | -10.526 | 0.1 | air | asphere |
| 13 | 5.184 | 1.42 | 1.59201 / 67.02 | element 7 |
| 14 | 12.685 | 0.8 | 2.00069 / 25.46 | element 8 |
| 15 | 3.389 | d15 | air |  |
| 16 | 28.421 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 17 | -19.743 | d17 | air |  |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.17638E-04 | -1.87398E-06 | -1.21415E-08 | 3.25687E-10 |
| 5 | 0 | 9.74365E-05 | 1.86507E-05 | -6.27883E-07 | -6.71787E-09 |
| 9 | 300.32 | -2.68737E-04 | -2.18216E-08 | -4.79877E-08 | 0 |
| 11 | 0 | -9.41932E-04 | -1.82332E-05 | -9.47875E-07 | 1.96272E-07 |
| 12 | 0 | 4.34113E-04 | -1.86904E-05 | -3.97394E-07 | 1.70317E-07 |
| 16 | 0 | 2.98825E-05 | 7.00636E-06 | -2.06857E-07 | 3.0866E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
