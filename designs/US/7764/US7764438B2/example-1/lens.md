# Zoom lens, 8 elements, 6.52 to 31.49 mm, f/3.34 to 5.13

- lens: US7764438B2/example-1
- source: US7764438B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.52 to 31.49
- f_number: 3.34 to 5.13
- half_field_deg: 33.33 to 6.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.52 to 31.49 mm at
f/3.34 to 5.13, with a half field of 33.33 to 6.86 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.52 | 3.34 | 33.325 | 0.888 | 9.594 | 2.588 | 3.97 |
| 2 | 10.34 | 4.13 | 20.655 | 3.391 | 7.371 | 6.839 | 2.889 |
| 3 | 16.32 | 4.69 | 13.11 | 6.624 | 5.056 | 9.075 | 2.921 |
| 4 | 22.52 | 4.94 | 9.595 | 8.834 | 3.198 | 9.881 | 3.487 |
| 5 | 31.49 | 5.13 | 6.86 | 11.201 | 1.53 | 10.843 | 2.806 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.547 | 0.806 | 1.84666 / 23.78 | element 1 |
| 2 | 12.113 | 3.328 | 1.58313 / 59.38 | element 2 |
| 3 | -51.993 | d3 | air | asphere |
| 4 | -12.716 | 0.903 | 1.8061 / 40.92 | element 3, asphere |
| 5 | 4.886 | 0.799 | air | asphere |
| 6 | 6.865 | 2.07 | 1.92286 / 18.9 | element 4 |
| 7 | 15.092 | d7 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 4.875 | 1.603 | 1.51633 / 64.14 | element 5, asphere |
| 10 | -10.936 | 0.1 | air | asphere |
| 11 | 7.923 | 2.002 | 1.7725 / 49.6 | element 6 |
| 12 | -5.497 | 0.396 | 1.7495 / 35.28 | element 7 |
| 13 | 3.424 | 0.809 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 23.383 | 1.873 | 1.7433 / 49.33 | element 8, asphere |
| 16 | -26.955 | d16 | air |  |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.2229E-05 | 3.2127E-08 | -6.3446E-10 | -1.3108E-11 | 0 | 0 | 0 |
| 4 | 0.089 | 4.9797E-04 | 8.9241E-06 | -6.0901E-07 | 9.7173E-09 | 0 | 0 | 0 |
| 5 | -0.406 | -1.6514E-04 | 8.136E-05 | -4.7494E-06 | 1.0945E-07 | 0 | 0 | 0 |
| 9 | -0.227 | -1.2046E-03 | -4.7553E-06 | 1.2824E-05 | -2.2331E-07 | 0 | 0 | 0 |
| 10 | 0 | 5.6789E-04 | -7.2183E-06 | 1.3519E-05 | 0 | 0 | 0 | 0 |
| 15 | -1.49 | 1.552E-04 | 1.4121E-06 | -1.0253E-12 | -2.3942E-09 | 1.7531E-11 | 2.0196E-11 | -7.59938E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.52 | mm | 0.0261 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 10.34 | mm | 0.0414 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 16.32 | mm | 0.0653 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 22.52 | mm | 0.0901 | printed | lens table of Example 1 in text.md |
| f_5 | focal length | position 5 | 31.49 | mm | 0.126 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The second asphere table is headed 10 and 16, but prints the radius 23.383, which is surface 15.
  The terms belong to surface 15; there they give a sharp picture at every position.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
