# Zoom lens, 7 elements, 4.517 to 12.894 mm, f/2.7 to 4.53

- lens: US7102830B2/example-3
- source: US7102830B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.517 to 12.894
- f_number: 2.7 to 4.53
- half_field_deg: 33.2 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic imaging system". It has 7 elements
and 2 aspheric surfaces. The focal length is 4.517 to 12.894 mm at f/2.7 to 4.53, with a half field
of 33.2 to 12.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.51654 | 2.6966 | 33.2 | 13.04719 | 2.50132 | 1.42171 |
| 2 | 8.69308 | 3.6424 | 18.2 | 4.68301 | 8.23787 | 1.17172 |
| 3 | 12.89427 | 4.5346 | 12.4 | 1.5 | 13.41197 | 1.39082 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.3736 | 0.7 | 1.7432 / 49.34 | element 1 |
| 2 | 4.9954 | 1.9854 | air | asphere |
| 3 | 8.1655 | 1.8 | 1.84666 / 23.78 | element 2 |
| 4 | 14.0441 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 3.6266 | 2 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 10 | 0.6 | 1.801 / 34.97 | element 4 |
| 8 | 3.0961 | 0.5 | air |  |
| 9 | 9.943 | 1.3 | 1.7725 / 49.6 | element 5 |
| 10 | -7 | 0.6 | 1.84666 / 23.78 | element 6 |
| 11 | -22.8619 | d11 | air |  |
| 12 | 22.8585 | 1.8 | 1.48749 / 70.23 | element 7 |
| 13 | -14.2847 | d13 | air |  |
| 14 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 15 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.2105 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -7.8016E-04 | 9.9584E-06 | -2.1487E-06 |
| 6 | 0 | -1.1067E-03 | 1.8539E-05 | -1.228E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.51654 | mm | 0.0181 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.69308 | mm | 0.0348 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 12.89427 | mm | 0.0516 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
