# Zoom lens, 8 elements, 6.78 to 32.88 mm, f/2.8 to 5.29

- lens: US7423813B2/example-3
- source: US7423813B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.78 to 32.88
- f_number: 2.8 to 5.29
- half_field_deg: 31.91 to 6.425
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
including the same". It has 8 elements and 5 aspheric surfaces. The focal length is 6.78 to 32.88 mm
at f/2.8 to 5.29, with a half field of 31.91 to 6.425 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.78 | 2.8 | 31.91 | 1.09 | 12.84 | 3.98 | 1.98 |
| 2 | 14.94 | 3.7 | 13.805 | 7.76 | 5.62 | 4.03 | 4.71 |
| 3 | 32.88 | 5.29 | 6.425 | 12.53 | 0.7 | 4.09 | 9.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.872 | 0.86 | 1.84666 / 23.78 | element 1 |
| 2 | 14.903 | 2.46 | 1.497 / 81.54 | element 2 |
| 3 | -178.548 | d3 | air |  |
| 4 | -18.365 | 1 | 1.8061 / 40.92 | element 3 |
| 5 | 5.839 | 1.71 | air | asphere |
| 6 | 11.404 | 1.5 | 1.92286 / 20.88 | element 4 |
| 7 | 40.773 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 5.455 | 2.6 | 1.497 / 81.54 | element 5, asphere |
| 10 | -379.928 | 0.1 | air | asphere |
| 11 | 5.299 | 0.5 | 2.00069 / 25.46 | element 6 |
| 12 | 3.532 | 2.2 | 1.56384 / 60.67 | element 7 |
| 13 | 13.169 | d13 | air |  |
| 14 | -6.157 | 1 | 1.62238 / 59.93 | element 8, asphere |
| 15 | -57.851 | d15 | air | asphere |
| 16 | infinity | 0.86 | 1.53996 / 59.45 |  |
| 17 | infinity | 0.27 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.77659E-04 | -1.40172E-05 | 4.32513E-08 | -1.4873E-08 |
| 9 | -0.041 | -4.30102E-04 | -4.52676E-06 | -1.24567E-06 | 0 |
| 10 | -33429.284 | -3.36864E-06 | 9.92967E-06 | -2.26508E-06 | 5.65164E-08 |
| 14 | -19.271 | -1.96367E-02 | 1.6322E-03 | -2.16157E-04 | 1.55737E-05 |
| 15 | 160.263 | -6.02585E-03 | 4.51098E-04 | -1.49008E-05 | 5.22561E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.78 | mm | 0.0271 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 14.94 | mm | 0.0598 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 32.88 | mm | 0.204 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
