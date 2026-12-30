# Zoom lens, 18 elements, 24.72 to 131 mm, f/4.12

- lens: US10895722B2/example-3
- source: US10895722B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 131
- f_number: 4.12
- half_field_deg: 41.19 to 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
18 elements and 4 aspheric surfaces. The focal length is 24.72 to 131 mm at f/4.12, with a half
field of 41.19 to 9.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d25 | d28 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 41.19 | 0.7 | 18.61 | 8.09 | 1.5 | 15.19 | 0.5 | 13.5 |
| 2 | 63.46 | 4.12 | 18.83 | 25.31 | 7.01 | 3.83 | 2.34 | 19.61 | 7.37 | 24.03 |
| 3 | 131 | 4.12 | 9.38 | 49.5 | 2.5 | 1 | 1.5 | 26.29 | 11.86 | 28.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 224.719 | 2.1 | 1.8081 / 22.8 | element 1 |
| 2 | 102.98 | 5.57 | 1.6516 / 58.5 | element 2 |
| 3 | 984.417 | 0.15 | air |  |
| 4 | 74.504 | 6.19 | 1.6516 / 58.5 | element 3 |
| 5 | 333.377 | d5 | air |  |
| 6 | 73.051 | 1.5 | 1.854 / 40.4 | element 4, asphere |
| 7 | 19.43 | 6.48 | air | asphere |
| 8 | -127.74 | 1.2 | 1.83481 / 42.7 | element 5 |
| 9 | 16.66 | 7.19 | 1.85478 / 24.8 | element 6 |
| 10 | -112.531 | 1.79 | air |  |
| 11 | -27.664 | 1.2 | 1.6516 / 58.5 | element 7 |
| 12 | -215.194 | d12 | air |  |
| 13 | infinity | 0.39 | air | stop |
| 14 | 29.749 | 5.05 | 1.59522 / 67.7 | element 8 |
| 15 | -174.694 | 0.15 | air |  |
| 16 | 42.985 | 3.69 | 1.76802 / 49.2 | element 9 |
| 17 | -394.873 | 2.77 | air | asphere |
| 18 | -39.498 | 1.2 | 1.95375 / 32.3 | element 10 |
| 19 | 18.712 | 7.29 | 1.738 / 32.3 | element 11 |
| 20 | -697.962 | d20 | air |  |
| 21 | 27.19 | 5.96 | 1.59522 / 67.7 | element 12 |
| 22 | -172.44 | 0.15 | air |  |
| 23 | 32.277 | 1.1 | 1.95375 / 32.3 | element 13 |
| 24 | 16.349 | 8.09 | 1.62263 / 58.2 | element 14 |
| 25 | -100.416 | d25 | air | asphere |
| 26 | -651.346 | 3.96 | 1.95375 / 32.3 | element 15 |
| 27 | -29.29 | 1.5 | 1.854 / 40.4 | element 16 |
| 28 | 64.019 | d28 | air | asphere |
| 29 | -17.962 | 1.4 | 1.755 / 52.3 | element 17 |
| 30 | -43.617 | d30 | air |  |
| 31 | 126.723 | 3.35 | 2.00069 / 25.5 | element 18 |
| 32 | -182.951 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.79357E-07 | 3.22785E-08 | -9.68674E-11 | 1.16477E-13 |
| 7 | 0 | -3.28962E-06 | 3.96021E-08 | 0 | 0 |
| 17 | 0 | -1.17933E-06 | -1.29723E-08 | -1.76069E-11 | -4.1823E-14 |
| 25 | 0 | 1.90607E-05 | 9.25597E-09 | -2.78303E-11 | 4.15978E-13 |
| 28 | 0 | -9.94405E-07 | -4.67833E-09 | 3.39269E-11 | -1.85752E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.5 | mm | 0.054 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 63.46 | mm | 0.254 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.03 | mm | 0.0961 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.27 | mm | 0.113 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
