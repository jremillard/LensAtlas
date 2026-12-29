# Zoom lens, 7 elements, 4.517 to 12.891 mm, f/2.73 to 4.52

- lens: US6744564B2/example-8
- source: US6744564B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.517 to 12.891
- f_number: 2.73 to 4.52
- half_field_deg: 33.2 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 4.517 to 12.891 mm at
f/2.73 to 4.52, with a half field of 33.2 to 12.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.51735 | 2.7264 | 33.2 | 14.10503 | 2.53628 | 0.92173 |
| 2 | 8.68968 | 3.4585 | 18.3 | 3.87916 | 6.24913 | 2.00866 |
| 3 | 12.89107 | 4.5154 | 12.4 | 1.5 | 13.18371 | 0.98271 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.183 | 0.7 | 1.7432 / 49.34 | element 1 |
| 2 | 5.2637 | 2 | air | asphere |
| 3 | 8.9627 | 1.8 | 1.84666 / 23.78 | element 2 |
| 4 | 15.6301 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 3.2578 | 2 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 2.7435 | 0.6 | air |  |
| 8 | 8.2026 | 2 | 1.762 / 40.1 | element 4 |
| 9 | -3.5116 | 0.65 | 1.84666 / 23.78 | element 5 |
| 10 | -34.7761 | d10 | air |  |
| 11 | 16.7864 | 0.65 | 1.84666 / 23.78 | element 6 |
| 12 | 9.4111 | 1.8 | 1.801 / 34.97 | element 7 |
| 13 | -70.135 | d13 | air |  |
| 14 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 15 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.2107 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -7.4871E-04 | 1.6887E-05 | -1.7692E-06 |
| 6 | 0 | -1.176E-03 | 5.5788E-05 | -2.4495E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.51735 | mm | 0.0181 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 8.68968 | mm | 0.0348 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 12.89107 | mm | 0.0516 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
