# Zoom lens, 13 elements, 5.92 to 57.19 mm, f/3.5 to 5.14

- lens: US7630142B2/example-7
- source: US7630142B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.92 to 57.19
- f_number: 3.5 to 5.14
- half_field_deg: 33.675 to 3.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system and imaging
system using the same". It has 13 elements and 7 aspheric surfaces. The focal length is 5.92 to
57.19 mm at f/3.5 to 5.14. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.92 | 3.5 | 33.675 | 0.56 | 15.49 | 8.02 | 1.4 | 3.94 | 8.8 |
| 2 | 17.67 | 3.95 | 11.4 | 10.49 | 5.33 | 0.83 | 4.31 | 4.89 | 12.12 |
| 3 | 57.19 | 5.14 | 3.64 | 18.34 | 1.03 | 0.94 | 8.92 | 10.61 | 1.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 633.665 | 1.22 | 1.84666 / 23.78 | element 1 |
| 2 | 50.33 | 2.8 | 1.48749 / 70.23 | element 2 |
| 3 | -80.739 | 0.15 | air |  |
| 4 | 19.524 | 3.17 | 1.58913 / 61.28 | element 3, asphere |
| 5 | 14313.525 | d5 | air | asphere |
| 6 | -229.738 | 0.84 | 1.7432 / 49.34 | element 4 |
| 7 | 7.215 | 2.69 | air | asphere |
| 8 | -16.087 | 0.78 | 1.72916 / 54.68 | element 5 |
| 9 | 23.566 | 1.56 | 1.92286 / 20.88 | element 6 |
| 10 | 365.979 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 98.169 | 1.22 | 1.83481 / 42.71 | element 7 |
| 13 | -58.012 | 10.3 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 10.954 | 4.87 | 1.497 / 81.61 | element 8, asphere |
| 16 | -10.658 | 0.15 | air | asphere |
| 17 | -24.588 | 0.75 | 1.883 / 40.76 | element 9 |
| 18 | 31.642 | 1.97 | 1.6727 / 32.1 | element 10 |
| 19 | -45.379 | d19 | air |  |
| 20 | 29.701 | 3.06 | 1.497 / 81.61 | element 11 |
| 21 | -14.406 | 0.7 | 1.90366 / 31.31 | element 12 |
| 22 | 20.241 | d22 | air |  |
| 23 | 88.742 | 2.54 | 1.58313 / 59.46 | element 13, asphere |
| 24 | -13.428 | d24 | air | asphere |
| 25 | infinity | 0.85 | 1.54771 / 62.84 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.148 | -3.72162E-06 | -8.21416E-08 | -7.5929E-10 | -3.86636E-12 |
| 5 | 0.148 | 6.32385E-06 | -1.23106E-07 | -7.39925E-10 | 9.42069E-13 |
| 7 | 0.148 | -1.94793E-04 | 2.03756E-06 | -4.21904E-08 | -2.05749E-09 |
| 15 | 0.148 | -1.53405E-04 | 1.14566E-06 | -2.68332E-08 | -6.5557E-10 |
| 16 | 0 | 1.88758E-04 | 2.90402E-06 | -8.02417E-08 | 2.85326E-10 |
| 23 | 0 | -2.31264E-04 | 8.09133E-06 | -4.77171E-07 | 1.2927E-08 |
| 24 | 0 | -1.02238E-04 | 4.65634E-06 | -3.32015E-07 | 9.70259E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.92 | mm | 0.0237 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 17.67 | mm | 0.0707 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 57.19 | mm | 0.229 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
