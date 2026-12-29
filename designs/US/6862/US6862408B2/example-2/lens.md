# Zoom lens, 9 elements, 4.443 to 12.964 mm, f/2.75 to 4.5

- lens: US6862408B2/example-2
- source: US6862408B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.443 to 12.964
- f_number: 2.75 to 4.5
- half_field_deg: 38 to 14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 9 elements and 3
aspheric surfaces. The focal length is 4.443 to 12.964 mm at f/2.75 to 4.5, with a half field of 38
to 14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 4.443 | 2.75 | 38 | 20.29 | 0.19 | 0.96 |
| 2 | 6.982 | 3.26 | 25.5 | 9.89 | 3.26 | 1.27 |
| 3 | 12.964 | 4.5 | 14 | 1.7 | 11.18 | 1.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.674 | 1 | 1.72916 / 54.68 | element 1 |
| 2 | 16.27 | 2.23 | air |  |
| 3 | 53.871 | 1 | 1.7859 / 44.2 | element 2 |
| 4 | 6.933 | 2.6 | air | asphere |
| 5 | 14.477 | 2.49 | 1.84666 / 23.78 | element 3 |
| 6 | 75.13 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 22.339 | 1.97 | 1.8061 / 40.92 | element 4, asphere |
| 9 | -32.495 | 0.1 | air |  |
| 10 | 5.78 | 2.43 | 1.7859 / 44.2 | element 5 |
| 11 | 4646.777 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | 4.287 | 1.66 | air |  |
| 13 | -71.661 | 1.52 | 1.48749 / 70.23 | element 7 |
| 14 | -16.125 | d14 | air |  |
| 15 | 30.255 | 1.89 | 1.48749 / 70.23 | element 8 |
| 16 | 224.778 | d16 | air |  |
| 17 | -715.92 | 2.46 | 1.48749 / 70.23 | element 9, asphere |
| 18 | -9.321 | 1 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.23 | -2.48383E-04 | -2.50032E-06 | 1.41426E-13 | -9.76753E-10 |
| 8 | 0.001 | -6.03222E-05 | -1.53579E-07 | -4.56287E-08 | 8.0228E-10 |
| 17 | -0.001 | -6.18342E-04 | 7.82501E-07 | -5.28304E-09 | -5.11357E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.443 | mm | 0.0178 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 6.982 | mm | 0.0279 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 12.964 | mm | 0.0519 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
