# Zoom lens, 9 elements, 6.61 to 31.76 mm, f/2.8 to 3.89

- lens: US7450314B2/example-6
- source: US7450314B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.61 to 31.76
- f_number: 2.8 to 3.89
- half_field_deg: 33.82 to 6.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.61 to 31.76 mm at
f/2.8 to 3.89, with a half field of 33.82 to 6.77 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.61 | 2.8 | 33.82 | 0.57 | 10.66 | 0.39 | 3.32 | 4.06 |
| 2 | 14.22 | 3.57 | 14.975 | 6.12 | 6.3 | 2.63 | 6.96 | 3.22 |
| 3 | 31.76 | 3.89 | 6.77 | 11.47 | 0.43 | 0.29 | 10.94 | 2.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.558 | 3.24 | 1.43875 / 94.93 | element 1, asphere |
| 2 | -52.051 | d2 | air | asphere |
| 3 | -44.85 | 0.8 | 1.883 / 40.76 | element 2, asphere |
| 4 | 9.992 | 2.19 | air | asphere |
| 5 | -8.538 | 0.7 | 1.58913 / 61.14 | element 3 |
| 6 | 35.581 | 1.47 | 1.92286 / 18.9 | element 4 |
| 7 | -25.525 | d7 | air |  |
| 8 | infinity | 0.37 | air | stop |
| 9 | 7.8 | 2.6 | 1.77377 / 47.17 | element 5, asphere |
| 10 | -6.8 | 0.6 | 1.68893 / 31.16 | element 6 |
| 11 | 19.25 | d11 | air | asphere |
| 12 | 5.36 | 2.1 | 1.883 / 40.76 | element 7 |
| 13 | -93.009 | 0.5 | 2.00069 / 25.46 | element 8 |
| 14 | 4.176 | d14 | air |  |
| 15 | 20.185 | 2.35 | 1.80518 / 25.42 | element 9 |
| 16 | -18.062 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.83244E-05 | -1.28024E-07 | 0 | 0 |
| 2 | 0 | 1.2173E-05 | -3.83119E-09 | 0 | 0 |
| 3 | 0 | 2.39553E-04 | -2.82074E-06 | 1.20596E-07 | -2.14299E-09 |
| 4 | -0.619 | 2.24098E-04 | 1.75073E-06 | 3.0803E-07 | -6.71731E-10 |
| 9 | -0.785 | 5.49617E-04 | 1.15403E-05 | -2.6016E-07 | -2.62162E-08 |
| 11 | 0 | 1.25458E-03 | 3.33752E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.61 | mm | 0.0264 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 14.22 | mm | 0.0569 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 31.76 | mm | 0.127 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
