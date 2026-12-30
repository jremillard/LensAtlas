# Zoom lens, 4 elements, 6.015 to 17.344 mm, f/3.11 to 5.15

- lens: US7209296B2/example-4
- source: US7209296B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.015 to 17.344
- f_number: 3.11 to 5.15
- half_field_deg: 32.1 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system
incorporating the same". It has 4 elements and 5 aspheric surfaces. The focal length is 6.015 to
17.344 mm at f/3.11 to 5.15, with a half field of 32.1 to 11.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 6.015 | 3.1115 | 32.1 | 12.9832 | 8.3569 |
| 2 | 11.9944 | 4.1841 | 17 | 4.143 | 13.0706 |
| 3 | 17.3441 | 5.1487 | 11.7 | 1.4 | 17.3669 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.1696 | 1 | 1.7432 / 49.34 | element 1 |
| 2 | 4.8359 | 1.6143 | air | asphere |
| 3 | 6.5785 | 1.6421 | 1.84666 / 23.78 | element 2 |
| 4 | 9.7896 | d4 | air |  |
| 5 | infinity | -0.3 | air | stop |
| 6 | 4.488 | 2.0086 | 1.497 / 81.54 | element 3, asphere |
| 7 | -5.2355 | 0.6212 | air | asphere |
| 8 | -4.2761 | 2.5138 | 1.68893 / 31.08 | element 4, asphere |
| 9 | -12.1262 | d9 | air | asphere |
| 10 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.6 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.3732 | 1.1763E-04 | 7.6055E-06 |
| 6 | 0 | -4.8314E-04 | -1.8704E-05 |
| 7 | 0 | 5.4417E-03 | -1.4828E-04 |
| 8 | 0 | 8.7473E-03 | -2.3686E-04 |
| 9 | 0 | 3.8519E-03 | 9.6677E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.015 | mm | 0.0241 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 11.9944 | mm | 0.048 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 17.3441 | mm | 0.0694 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
