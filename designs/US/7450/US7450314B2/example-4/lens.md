# Zoom lens, 9 elements, 6.61 to 31.74 mm, f/3.37 to 5

- lens: US7450314B2/example-4
- source: US7450314B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.61 to 31.74
- f_number: 3.37 to 5
- half_field_deg: 32.74 to 6.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.61 to 31.74 mm at
f/3.37 to 5, with a half field of 32.74 to 6.87 degrees. The table gives 3 positions.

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
| 1 | 6.61 | 3.37 | 32.74 | 0.57 | 10.77 | 0.48 | 3.35 | 4.24 |
| 2 | 14.94 | 4.23 | 14.235 | 5.62 | 5.68 | 1.92 | 7.18 | 3.64 |
| 3 | 31.74 | 5 | 6.865 | 9.27 | 0.43 | 0.15 | 12.47 | 2.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.006 | 3.21 | 1.497 / 81.54 | element 1, asphere |
| 2 | -63.961 | d2 | air | asphere |
| 3 | -62.128 | 0.8 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 8.732 | 2.19 | air | asphere |
| 5 | -9.634 | 0.71 | 1.6968 / 55.53 | element 3 |
| 6 | 27.04 | 1.51 | 1.92286 / 18.9 | element 4 |
| 7 | -27.632 | d7 | air |  |
| 8 | infinity | 0.37 | air | stop |
| 9 | 7.059 | 2.61 | 1.77377 / 47.17 | element 5, asphere |
| 10 | -5.168 | 0.6 | 1.68893 / 31.16 | element 6 |
| 11 | 13.827 | d11 | air | asphere |
| 12 | 5.051 | 1.62 | 1.816 / 46.62 | element 7 |
| 13 | 12.402 | 0.5 | 2.00069 / 25.46 | element 8 |
| 14 | 4.165 | d14 | air |  |
| 15 | 38.36 | 2.35 | 2.00069 / 25.46 | element 9 |
| 16 | -17.347 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.80006E-05 | -1.32046E-07 | 0 | 0 |
| 2 | 0 | 1.72341E-05 | -4.0426E-08 | 0 | 0 |
| 3 | 0 | 3.30809E-04 | -6.93335E-06 | 1.83679E-07 | -2.54736E-09 |
| 4 | -1.404 | 5.12084E-04 | 2.34364E-06 | 2.19326E-07 | 1.22205E-09 |
| 9 | -3.142 | 1.44837E-03 | -1.26704E-05 | 5.36646E-07 | -1.42543E-07 |
| 11 | 0 | 1.60777E-03 | 4.12926E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.61 | mm | 0.0264 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 14.94 | mm | 0.0598 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 31.74 | mm | 0.127 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
