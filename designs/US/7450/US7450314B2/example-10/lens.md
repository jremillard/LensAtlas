# Zoom lens, 9 elements, 6.8 to 32.66 mm, f/3.49 to 4.76

- lens: US7450314B2/example-10
- source: US7450314B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.8 to 32.66
- f_number: 3.49 to 4.76
- half_field_deg: 32.48 to 6.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.8 to 32.66 mm at
f/3.49 to 4.76, with a half field of 32.48 to 6.49 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d11 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.8 | 3.49 | 32.48 | 0.88 | 11.55 | 1.18 | 1.95 | 3.17 |
| 2 | 14.91 | 4.36 | 14.47 | 5.17 | 3.72 | 0.96 | 3.81 | 5.83 |
| 3 | 32.66 | 4.76 | 6.485 | 13.64 | 1.44 | 0.73 | 8.34 | 1.86 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.179 | 4.11 | 1.497 / 81.54 | element 1, asphere |
| 2 | -34.04 | 0.2 | 1.63545 / 22.92 | element 2 |
| 3 | -95.646 | d3 | air | asphere |
| 4 | -33.31 | 0.9 | 1.8061 / 40.92 | element 3 |
| 5 | 4.647 | 1.32 | air | asphere |
| 6 | 7.649 | 2.09 | 1.92286 / 18.9 | element 4 |
| 7 | 16.056 | d7 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 7.188 | 2.7 | 1.77377 / 47.17 | element 5, asphere |
| 10 | -5.392 | 0.91 | 1.68893 / 31.16 | element 6 |
| 11 | 54.673 | d11 | air | asphere |
| 12 | 17.95 | 1.74 | 1.6968 / 55.53 | element 7 |
| 13 | -8.845 | 0.72 | air |  |
| 14 | -10.921 | 0.5 | 1.90366 / 31.31 | element 8 |
| 15 | 7.234 | d15 | air |  |
| 16 | 14.599 | 1.59 | 1.81474 / 37.03 | element 9, asphere |
| 17 | -40.314 | d17 | air |  |
| 18 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.826 | 1.03379E-05 | -2.01239E-07 | 0 | 0 |
| 3 | 1.784 | -2.77315E-07 | -2.94961E-07 | 2.43473E-09 | -8.22779E-12 |
| 5 | -0.334 | -3.38011E-04 | -9.96792E-06 | 4.76829E-08 | -2.34761E-08 |
| 9 | 0 | -2.95167E-06 | 6.99688E-06 | -6.48133E-07 | -6.22402E-08 |
| 11 | -324.76 | 1.60885E-03 | 3.65148E-05 | 0 | 0 |
| 16 | 1.713 | -9.38455E-05 | 4.42581E-06 | -1.51586E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.8 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 14.91 | mm | 0.0596 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 32.66 | mm | 0.131 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
