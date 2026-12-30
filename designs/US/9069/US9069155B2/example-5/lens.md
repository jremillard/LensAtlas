# Zoom lens, 13 elements, 4.88 to 119.58 mm, f/1.67 to 3.98

- lens: US9069155B2/example-5
- source: US9069155B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.88 to 119.58
- f_number: 1.67 to 3.98
- half_field_deg: 31.05 to 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 3 aspheric surfaces. The focal length is 4.88 to 119.58 mm at f/1.67 to 3.98, with a
half field of 31.05 to 1.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 4.88 | 1.67 | 31.05 | 0.85 | 25.89 | 8.06 | 9.96 |
| 2 | 119.58 | 3.98 | 1.4 | 25.44 | 1.3 | 17.45 | 0.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.0157 | 1.3 | 1.80518 / 25.4 | element 1 |
| 2 | 28.7356 | 5.41 | 1.60311 / 60.6 | element 2 |
| 3 | 116.6528 | 0.1 | air |  |
| 4 | 39.4451 | 3.75 | 1.497 / 81.5 | element 3 |
| 5 | 231.3814 | 0.1 | air |  |
| 6 | 28.4316 | 3.6 | 1.7725 / 49.6 | element 4 |
| 7 | 65.0678 | d7 | air |  |
| 8 | 40.7146 | 0.6 | 1.834 / 37.2 | element 5 |
| 9 | 5.4691 | 3.1 | air |  |
| 10 | -37.625 | 0.61 | 1.92 / 30.5 | element 6 |
| 11 | 8.2605 | 2.8 | 1.92286 / 18.9 | element 7 |
| 12 | -135.4964 | 0.1 | air |  |
| 13 | 28.5749 | 0.9 | 1.50957 / 56.4 | element 8, asphere |
| 14 | 39.169 | d14 | air | asphere |
| 15 | infinity | 1.4 | air | stop |
| 16 | 10.4585 | 3.2 | 1.864 / 40.6 | element 9 |
| 17 | 47.1692 | 0.25 | air | asphere |
| 18 | 10.2 | 0.6 | 1.94595 / 18 | element 10 |
| 19 | 7.15 | d19 | air |  |
| 20 | 19.905 | 2.75 | 1.48749 / 70.2 | element 11 |
| 21 | -15.0801 | 0.6 | air |  |
| 22 | -11 | 0.55 | 1.92286 / 20.9 | element 12 |
| 23 | -18.0786 | 0.1 | air |  |
| 24 | -114.5816 | 1.8 | 1.60311 / 60.6 | element 13 |
| 25 | -15.5281 | d25 | air |  |
| 26 | infinity | 1.61 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.36 | air |  |
| 28 | infinity | 0.32 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0.262517 | -4.8378036E-03 | 6.5596494E-04 | 3.586742E-05 | -6.3866582E-07 | -1.5635587E-06 | -5.2035323E-07 | -5.7309129E-08 |
| 14 | 0.1690145 | -4.6529731E-03 | 2.8959743E-04 | 3.9520978E-05 | -8.4174638E-07 | -1.506827E-06 | -5.0298014E-07 | -8.0637828E-08 |
| 17 | 0.0049383 | -2.4998161E-05 | 1.39622E-04 | -6.9975327E-06 | 3.2533518E-07 | -1.7502351E-07 | 4.6016663E-09 | 1.1560018E-08 |

| surface | A10 |
|---|---|
| 13 | 2.3057055E-08 |
| 14 | 2.1977338E-08 |
| 17 | -1.2961096E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.88 | mm | 0.0195 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 119.58 | mm | 0.478 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
