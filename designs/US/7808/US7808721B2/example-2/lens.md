# Zoom lens, 7 elements, 8.14 to 23.43 mm, f/1.85 to 3.48

- lens: US7808721B2/example-2
- source: US7808721B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.14 to 23.43
- f_number: 1.85 to 3.48
- half_field_deg: 30.965 to 10.525
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system". It has 7 elements and 9
aspheric surfaces. The focal length is 8.14 to 23.43 mm at f/1.85 to 3.48, with a half field of
30.965 to 10.525 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 8.14 | 1.85 | 30.965 | 21.66 | 4.72 | 0.9 | 3.14 |
| 2 | 13.53 | 2.44 | 17.98 | 11.45 | 10.2 | 1.21 | 2.14 |
| 3 | 23.43 | 3.48 | 10.525 | 4.17 | 18.25 | 2.48 | 0.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.816 | 0.9 | 1.43875 / 94.93 | element 1, asphere |
| 2 | 25.057 | d2 | air | asphere |
| 3 | 37.24 | 1.66 | 1.6935 / 53.2 | element 2, asphere |
| 4 | -20.795 | 0.85 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 6.489 | 2.89 | 1.883 / 40.76 | element 3 |
| 7 | 18.77 | 0.55 | 1.83918 / 23.85 | element 4 |
| 8 | 4.726 | d8 | air | asphere |
| 9 | -7.273 | 0.8 | 1.92286 / 18.9 | element 5 |
| 10 | -10.26 | 0.14 | air |  |
| 11 | 73.301 | 2.89 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -8.705 | d12 | air | asphere |
| 13 | 51.991 | 1 | 1.6935 / 53.2 | element 7, asphere |
| 14 | 82.598 | d14 | air | asphere |
| 15 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.18 | 1.40655E-04 | -1.80459E-07 | 0 | 0 |
| 2 | -1.851 | 7.57636E-05 | 8.16426E-07 | -3.52579E-09 | 0 |
| 3 | 0.345 | -1.00415E-04 | 9.13285E-07 | -5.30604E-08 | -1.70089E-09 |
| 4 | -19.177 | -2.82138E-04 | 6.17656E-06 | -2.15982E-07 | 1.04026E-09 |
| 8 | 0.046 | -7.00739E-05 | -7.43442E-08 | 3.15359E-08 | 2.80403E-08 |
| 11 | 9.9 | -1.65424E-04 | -2.6228E-06 | 0 | 0 |
| 12 | 0.071 | 1.40802E-04 | -1.28528E-06 | 0 | 0 |
| 13 | -3.83 | -1.61854E-04 | -4.23404E-06 | 0 | 0 |
| 14 | 0 | 0 | 0 | -1.27169E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.14 | mm | 0.0326 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 13.53 | mm | 0.0541 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 23.43 | mm | 0.0937 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
