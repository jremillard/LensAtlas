# Zoom lens, 10 elements, 6.813 to 19.653 mm, f/3.57 to 5.1

- lens: US7372635B2/example-3
- source: US7372635B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.813 to 19.653
- f_number: 3.57 to 5.1
- half_field_deg: 30.6 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Optical path bending type zoom lens system and
image taking apparatus including the same". It has 10 elements and 6 aspheric surfaces. The focal
length is 6.813 to 19.653 mm at f/3.57 to 5.1, with a half field of 30.6 to 10.9 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.813 | 3.57 | 30.6 | 0.6 | 5.56 | 7.85 | 3 | 3.21 |
| 2 | 11.525 | 4 | 17.9 | 3.5 | 2.66 | 5.28 | 5.69 | 3.09 |
| 3 | 19.653 | 5.1 | 10.9 | 5.27 | 0.9 | 1.1 | 9.96 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -205.452 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 10.665 | 1.52 | air |  |
| 3 | infinity | 7.4 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 15.074 | 2.49 | 1.76802 / 49.24 | element 2, asphere |
| 6 | -14.697 | d6 | air | asphere |
| 7 | 153.51 | 0.7 | 1.883 / 40.76 | element 3 |
| 8 | 13.647 | 1.15 | air |  |
| 9 | -11.094 | 0.7 | 1.883 / 40.76 | element 4 |
| 10 | 16.398 | 1.8 | 1.92286 / 20.88 | element 5 |
| 11 | -32.399 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.297 | 2.43 | 1.58913 / 61.25 | element 6, asphere |
| 14 | -24.419 | 0.2 | air | asphere |
| 15 | 9.855 | 2.6 | 1.497 / 81.54 | element 7 |
| 16 | -150.333 | 0.8 | air |  |
| 17 | 19.7 | 1.77 | 1.60172 / 60.6 | element 8 |
| 18 | -32.398 | 0.8 | 1.84666 / 23.78 | element 9 |
| 19 | 4.457 | d19 | air |  |
| 20 | 15.828 | 2.49 | 1.525 / 55.8 | element 10, asphere |
| 21 | -15.755 | d21 | air | asphere |
| 22 | infinity | 0.88 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.89 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -0.000126135 | 2.52905e-06 | -4.00946e-08 | -1.87589e-09 |
| 6 | 0 | -4.93971e-06 | 3.84372e-06 | -1.00573e-07 | -6.58744e-10 |
| 13 | 0 | -0.000202391 | -4.63863e-07 | -2.67686e-08 | -1.07522e-08 |
| 14 | 0 | 0.000106475 | 2.61409e-06 | -3.62177e-07 |  |
| 20 | 0 | 0.000410682 | -2.65177e-05 | 1.17779e-06 | -3.98281e-08 |
| 21 | 0 | 0.000352819 | -1.96304e-05 | 7.23922e-07 | -3.11244e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.813 | mm | 0.0273 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.525 | mm | 0.0461 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 19.653 | mm | 0.0786 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
