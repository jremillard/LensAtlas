# Zoom lens, 13 elements, 4.5 to 99.02 mm, f/1.67 to 3.39

- lens: US9069155B2/example-11
- source: US9069155B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.5 to 99.02
- f_number: 1.67 to 3.39
- half_field_deg: 36 to 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 3 aspheric surfaces. The focal length is 4.5 to 99.02 mm at f/1.67 to 3.39, with a
half field of 36 to 1.8 degrees. The table gives 2 positions.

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
| 1 | 4.5 | 1.67 | 36 | 0.85 | 24.56 | 7.8 | 9.36 |
| 2 | 99.02 | 3.39 | 1.8 | 24.11 | 1.3 | 13.93 | 3.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.9932 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 29.8701 | 5.41 | 1.497 / 81.5 | element 2 |
| 3 | 118.6221 | 0.1 | air |  |
| 4 | 47.2715 | 3.75 | 1.62299 / 58.2 | element 3 |
| 5 | 343.5255 | 0.1 | air |  |
| 6 | 26.1218 | 3.3 | 1.72916 / 54.7 | element 4 |
| 7 | 79.1617 | d7 | air |  |
| 8 | 78.9942 | 0.7 | 1.90366 / 31.3 | element 5 |
| 9 | 5.8156 | 3.3 | air |  |
| 10 | -24.6951 | 0.71 | 1.883 / 40.8 | element 6 |
| 11 | 10.7517 | 2.8 | 1.92286 / 18.9 | element 7 |
| 12 | -38.5186 | 0.1 | air |  |
| 13 | 25 | 0.9 | 1.50957 / 56.4 | element 8, asphere |
| 14 | 20 | d14 | air | asphere |
| 15 | infinity | 1.4 | air | stop |
| 16 | 9.7443 | 3.2 | 1.80348 / 40.5 | element 9 |
| 17 | 35.752 | 0.65 | air | asphere |
| 18 | 10.2 | 0.64 | 1.94595 / 18 | element 10 |
| 19 | 7.15 | d19 | air |  |
| 20 | 22.126 | 3 | 1.48749 / 70.2 | element 11 |
| 21 | -11.6853 | 0.35 | air |  |
| 22 | -9.2827 | 0.68 | 1.84666 / 23.8 | element 12 |
| 23 | -24.049 | 0.1 | air |  |
| 24 | 116.4334 | 1.95 | 1.713 / 53.9 | element 13 |
| 25 | -14.6797 | d25 | air |  |
| 26 | infinity | 1.61 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.36 | air |  |
| 28 | infinity | 0.32 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.88 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0.202058 | -2.8815869E-03 | 3.9943435E-04 | 3.2140571E-05 | -2.6235335E-07 | -1.2487338E-06 | -3.7202281E-07 | -2.4727401E-08 |
| 14 | 0.1749354 | -3.0483447E-03 | 2.2579074E-04 | 1.6640159E-05 | -2.3618607E-06 | -1.1193137E-06 | -2.9528632E-07 | -3.8343963E-08 |
| 17 | 0.0256088 | 1.1243008E-04 | 5.772893E-05 | 1.3271375E-05 | 4.6852087E-07 | -3.8121064E-07 | -5.8228923E-08 | 2.8185823E-08 |

| surface | A10 |
|---|---|
| 13 | 2.3853316E-08 |
| 14 | 2.2866928E-08 |
| 17 | -2.3735806E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 99.02 | mm | 0.396 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
