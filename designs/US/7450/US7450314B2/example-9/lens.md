# Zoom lens, 10 elements, 6.57 to 32.07 mm, f/3.5 to 4.85

- lens: US7450314B2/example-9
- source: US7450314B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.57 to 32.07
- f_number: 3.5 to 4.85
- half_field_deg: 32.8 to 6.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 10 elements and 7 aspheric surfaces. The focal length is 6.57 to 32.07 mm at
f/3.5 to 4.85, with a half field of 32.8 to 6.54 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d12 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.57 | 3.5 | 32.795 | 1 | 10.59 | 1 | 2.8 | 2.5 |
| 2 | 16.41 | 4.33 | 12.615 | 8.04 | 3.97 | 1.52 | 3.62 | 4.16 |
| 3 | 32.07 | 4.85 | 6.545 | 13.09 | 0.7 | 1 | 7.45 | 2.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.251 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 13.327 | 3.4 | 1.497 / 81.54 | element 2 |
| 3 | -42.643 | d3 | air | asphere |
| 4 | -13.115 | 1 | 1.8061 / 40.92 | element 3, asphere |
| 5 | 4.791 | 1.28 | air | asphere |
| 6 | 9.519 | 1.8 | 1.92286 / 18.9 | element 4 |
| 7 | 38.948 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 3.888 | 2.53 | 1.52943 / 62.18 | element 5, asphere |
| 10 | 39.08 | 0.5 | 1.72652 / 33.34 | element 6 |
| 11 | 3.988 | 1.5 | 1.58913 / 61.14 | element 7 |
| 12 | -57.212 | d12 | air | asphere |
| 13 | 11.996 | 1.3 | 1.56383 / 63.3 | element 8 |
| 14 | -35.562 | 0.12 | air |  |
| 15 | 357.078 | 1 | 1.7432 / 49.34 | element 9 |
| 16 | 6.248 | d16 | air |  |
| 17 | 14.131 | 1.8 | 1.4996 / 69.1 | element 10, asphere |
| 18 | 137.309 | d18 | air | asphere |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -13.953 | 2.2204E-06 | 2.13142E-07 | -5.00555E-09 | 4.34307E-11 |
| 4 | -0.282 | 5.79412E-05 | 1.21102E-05 | -3.16947E-07 | 3.45495E-09 |
| 5 | -0.153 | -1.17492E-03 | -3.86799E-06 | -7.53741E-08 | -3.29813E-08 |
| 9 | 0 | -6.1553E-04 | 9.8936E-06 | -2.55834E-06 | 1.12022E-07 |
| 12 | 0 | 3.36988E-03 | 2.09567E-04 | 1.80226E-05 | 3.39632E-06 |
| 17 | -5.509 | -4.86005E-04 | 2.05791E-06 | 6.81933E-08 | -1.63046E-07 |
| 18 | 0 | -8.04617E-04 | -4.65109E-05 | 1.78265E-06 | -1.49862E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.57 | mm | 0.0263 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 16.41 | mm | 0.0656 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 32.07 | mm | 0.128 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
