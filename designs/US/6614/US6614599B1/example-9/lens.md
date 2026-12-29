# Zoom lens, 9 elements, 2.378 to 6.854 mm, f/2.36 to 3.99

- lens: US6614599B1/example-9
- source: US6614599B1
- example: Example 9, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.378 to 6.854
- f_number: 2.36 to 3.99
- half_field_deg: 37.9 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system, and image pickup system
using the same". It has 9 elements and 3 aspheric surfaces. The focal length is 2.378 to 6.854 mm at
f/2.36 to 3.99, with a half field of 37.9 to 14.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 |
|---|---|---|---|---|---|
| 1 | 2.378 | 2.36 | 37.9 | 9.3 | 0.54 |
| 2 | 4.04 | 2.96 | 23.7 | 3.79 | 2.72 |
| 3 | 6.854 | 3.99 | 14.4 | 0.54 | 6.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.595 | 0.6 | 1.6968 / 55.53 | element 1 |
| 2 | 5.379 | 1.31 | air |  |
| 3 | 14.644 | 0.52 | 1.7859 / 44.2 | element 2 |
| 4 | 4.611 | 0.05 | 1.52555 / 52.45 | element 3 |
| 5 | 3.785 | 1.48 | air | asphere |
| 6 | 6.675 | 1.21 | 1.80518 / 25.42 | element 4 |
| 7 | 17.397 | d7 | air |  |
| 8 | infinity | 0.51 | air | stop |
| 9 | 16.657 | 0.87 | 1.60311 / 60.64 | element 5, asphere |
| 10 | -7.02 | 0.27 | air |  |
| 11 | 2.842 | 1.93 | 1.61272 / 58.72 | element 6 |
| 12 | -48.288 | 0.27 | 1.74077 / 27.79 | element 7 |
| 13 | 2.086 | 1.19 | air |  |
| 14 | -11.321 | 0.74 | 1.51633 / 64.14 | element 8 |
| 15 | -5.077 | d15 | air |  |
| 16 | 21.219 | 1.34 | 1.56384 / 60.67 | element 9, asphere |
| 17 | -5.168 | 2.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.74462E-03 | 6.30526E-09 | -7.64294E-06 | -5.31771E-07 |
| 9 | 0 | -1.28741E-03 | -1.41016E-04 | 6.14338E-05 | -9.42124E-06 |
| 16 | 0 | -3.49985E-03 | 3.5156E-04 | -6.00944E-05 | 4.17522E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.378 | mm | 0.00951 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 4.04 | mm | 0.0162 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 6.854 | mm | 0.0274 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
