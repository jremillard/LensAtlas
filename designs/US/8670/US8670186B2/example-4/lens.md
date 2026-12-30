# Zoom lens, 13 elements, 4.81 to 102.22 mm, f/1.66 to 3.45

- lens: US8670186B2/example-4
- source: US8670186B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.81 to 102.22
- f_number: 1.66 to 3.45
- half_field_deg: 32.9 to 1.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 3 aspheric surfaces. The focal length is 4.81 to 102.22 mm at f/1.66 to 3.45, with a
half field of 32.9 to 1.75 degrees. The table gives 2 positions.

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
| 1 | 4.81 | 1.66 | 32.9 | 0.65 | 25.04 | 8.47 | 10.41 |
| 2 | 102.22 | 3.45 | 1.75 | 24.49 | 1.2 | 14.46 | 4.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.5056 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 32.5 | 5.48 | 1.497 / 81.5 | element 2 |
| 3 | 221.3402 | 0.1 | air |  |
| 4 | 36.9662 | 3.95 | 1.497 / 81.5 | element 3 |
| 5 | 179.0131 | 0.1 | air |  |
| 6 | 28.8416 | 3.37 | 1.72916 / 54.7 | element 4 |
| 7 | 68.129 | d7 | air |  |
| 8 | 80.7417 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 5.9188 | 2.8 | air |  |
| 10 | -110.9857 | 0.61 | 1.90366 / 31.3 | element 6 |
| 11 | 8.2605 | 3.05 | 1.92286 / 18.9 | element 7 |
| 12 | 233.2473 | 0.1 | air |  |
| 13 | 31.6059 | 1.1 | 1.53389 / 56 | element 8, asphere |
| 14 | 30.7974 | d14 | air | asphere |
| 15 | infinity | 1.4 | air | stop |
| 16 | 9.7666 | 3 | 1.77377 / 47.2 | element 9 |
| 17 | 49.3791 | 0.7 | air | asphere |
| 18 | 9.4061 | 0.6 | 1.92286 / 18.9 | element 10 |
| 19 | 6.8129 | d19 | air |  |
| 20 | 23.4397 | 2.4 | 1.51633 / 64.1 | element 11 |
| 21 | -24 | 0.73 | air |  |
| 22 | -9.95 | 0.55 | 1.92286 / 18.9 | element 12 |
| 23 | -14.6 | 0.1 | air |  |
| 24 | infinity | 1.8 | 1.62299 / 58.2 | element 13 |
| 25 | -14.319 | d25 | air |  |
| 26 | infinity | 1.7 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0.259048 | -5.4323387E-03 | 1.8458669E-02 | -8.3800156E-02 | 2.2884078E-01 | -4.0828552E-01 | 5.0957713E-01 | -4.6399401E-01 |
| 14 | 0.1819002 | -3.8851571E-03 | 4.8333654E-04 | 2.5146645E-05 | -7.7664992E-06 | -2.0432233E-06 | -3.4832048E-07 | -2.5233303E-08 |
| 17 | 0.0121809 | 6.8931245E-05 | 1.1744637E-04 | -7.8144425E-06 | -3.1884284E-07 | 6.5799076E-07 | -3.4687244E-08 | -1.4287516E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 13 | 3.1667363E-01 | -1.648069E-01 | 6.6048569E-02 | -2.0454941E-02 | 4.8821794E-03 | -8.8938937E-04 | 1.2134201E-04 |
| 14 | 2.4372757E-08 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | 1.3837675E-09 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 13 | -1.1997289E-05 | 8.1144363E-07 | -3.3572686E-08 | 6.40642E-10 |
| 14 | 0 | 0 | 0 | 0 |
| 17 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.81 | mm | 0.0192 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 102.22 | mm | 0.409 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
