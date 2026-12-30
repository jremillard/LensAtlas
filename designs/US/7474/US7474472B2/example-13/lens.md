# Zoom lens, 6 elements, 8.04 to 22.91 mm, f/1.79 to 2.75

- lens: US7474472B2/example-13
- source: US7474472B2
- example: Example 13, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.04 to 22.91
- f_number: 1.79 to 2.75
- half_field_deg: 31.075 to 10.815
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging system comprising the
same". It has 6 elements and 7 aspheric surfaces. The focal length is 8.04 to 22.91 mm at f/1.79 to
2.75. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 8.04 | 1.79 | 31.075 | 23.22 | 5.2 | 1.71 | 1.58 |
| 2 | 11.69 | 1.99 | 20.79 | 11.29 | 4.91 | 2.91 | 2.27 |
| 3 | 22.91 | 2.75 | 10.815 | 0.4 | 12.25 | 6.99 | 0.76 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.536 | 0.9 | 1.43875 / 94.93 | element 1, asphere |
| 2 | 19.004 | d2 | air | asphere |
| 3 | 10.959 | 2.4 | 1.6935 / 53.21 | element 2, asphere |
| 4 | -86.829 | 0.8 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 7.563 | 2 | 1.816 / 46.62 | element 3 |
| 7 | 11.746 | 0.55 | 1.92286 / 20.88 | element 4 |
| 8 | 5.783 | d8 | air |  |
| 9 | 8.932 | 2.2 | 1.59201 / 67.02 | element 5, asphere |
| 10 | 28.85 | d10 | air | asphere |
| 11 | -16.006 | 1 | 1.68893 / 31.07 | element 6 |
| 12 | -19.735 | d12 | air | asphere |
| 13 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.31292E-04 | -1.13962E-05 | 2.47541E-07 | -3.22394E-09 | 2.47078E-11 | -8.24959E-14 |
| 2 | 0.936 | 2.51032E-04 | -7.1257E-06 | 7.42959E-08 | 0 | 0 | 0 |
| 3 | -0.469 | -8.90377E-05 | -2.70516E-06 | 1.3492E-07 | -6.48691E-09 | 0 | 0 |
| 4 | 0 | -4.79022E-05 | -2.20902E-06 | 5.88068E-08 | -4.52956E-09 | 0 | 0 |
| 9 | -0.354 | -1.20596E-04 | -4.73292E-06 | -2.19357E-07 | 0 | 0 | 0 |
| 10 | 0 | -2.0208E-04 | -1.42932E-05 | 0 | 0 | 0 | 0 |
| 12 | 0 | 1.30109E-03 | -2.61566E-05 | 1.01606E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.04 | mm | 0.0322 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 11.69 | mm | 0.0468 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 22.91 | mm | 0.0916 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
