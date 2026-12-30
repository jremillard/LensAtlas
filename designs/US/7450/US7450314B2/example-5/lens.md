# Zoom lens, 9 elements, 6.61 to 31.75 mm, f/2.8 to 3.91

- lens: US7450314B2/example-5
- source: US7450314B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.61 to 31.75
- f_number: 2.8 to 3.91
- half_field_deg: 33.87 to 6.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.61 to 31.75 mm at
f/2.8 to 3.91, with a half field of 33.87 to 6.79 degrees. The table gives 3 positions.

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
| 1 | 6.61 | 2.8 | 33.865 | 0.57 | 10.77 | 0.38 | 3.32 | 4.05 |
| 2 | 14.27 | 3.58 | 14.965 | 6.16 | 6.27 | 2.63 | 6.97 | 3.22 |
| 3 | 31.75 | 3.91 | 6.785 | 11.61 | 0.43 | 0.28 | 11 | 2.76 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.666 | 3.2 | 1.43875 / 94.93 | element 1, asphere |
| 2 | -54.521 | d2 | air | asphere |
| 3 | -38.229 | 0.8 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 9.63 | 2.19 | air | asphere |
| 5 | -8.74 | 0.7 | 1.58913 / 61.14 | element 3 |
| 6 | 32.581 | 1.48 | 1.92286 / 18.9 | element 4 |
| 7 | -27.615 | d7 | air |  |
| 8 | infinity | 0.37 | air | stop |
| 9 | 7.8 | 2.57 | 1.77377 / 47.17 | element 5, asphere |
| 10 | -6.8 | 0.61 | 1.68893 / 31.16 | element 6 |
| 11 | 19.246 | d11 | air | asphere |
| 12 | 5.37 | 2.06 | 1.883 / 40.76 | element 7 |
| 13 | -129.784 | 0.51 | 2.00069 / 25.46 | element 8 |
| 14 | 4.191 | d14 | air |  |
| 15 | 20.499 | 2.35 | 1.80518 / 25.42 | element 9 |
| 16 | -17.739 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.81359E-05 | -1.31494E-07 | 0 | 0 |
| 2 | 0 | 1.01441E-05 | -3.0888E-09 | 0 | 0 |
| 3 | 0 | 2.78275E-04 | -3.87019E-06 | 1.47604E-07 | -2.32474E-09 |
| 4 | -0.584 | 2.50636E-04 | 2.47399E-06 | 2.47163E-07 | 4.96916E-09 |
| 9 | -0.811 | 5.56562E-04 | 1.18629E-05 | -2.52008E-07 | -2.82755E-08 |
| 11 | 0 | 1.25468E-03 | 3.36566E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.61 | mm | 0.0264 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 14.27 | mm | 0.0571 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 31.75 | mm | 0.127 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
