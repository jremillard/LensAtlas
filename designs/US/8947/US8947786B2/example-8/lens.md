# Zoom lens, 14 elements, 2.75 to 9.47 mm, f/1.36 to 2.88

- lens: US8947786B2/example-8
- source: US8947786B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.75 to 9.47
- f_number: 1.36 to 2.88
- half_field_deg: 58.815 to 17.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 14 elements and 4 aspheric surfaces. The focal length is 2.75 to 9.47 mm
at f/1.36 to 2.88, with a half field of 58.815 to 17.98 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d14 | d15 | d23 |
|---|---|---|---|---|---|---|
| 1 | 2.75 | 1.36 | 58.815 | 14.07 | 13.37 | 0.8 |
| 2 | 6.11 | 1.78 | 27.66 | 1.98 | 7.35 | 6.82 |
| 3 | 9.47 | 2.88 | 17.98 | 2.75 | 1.34 | 12.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.7602 | 4 | 1.7725 / 49.6 | element 1 |
| 2 | 23.6982 | 4.5 | air |  |
| 3 | 30.7259 | 4 | 1.84666 / 23.8 | element 2 |
| 4 | 35.6786 | 0.99 | air |  |
| 5 | 24.3632 | 3 | 1.72916 / 54.7 | element 3 |
| 6 | 10.3532 | 3.87 | air |  |
| 7 | 21.5759 | 0.8 | 1.7725 / 49.6 | element 4 |
| 8 | 7.442 | 4.32 | air |  |
| 9 | infinity | 0.8 | 1.497 / 81.5 | element 5 |
| 10 | 14.4378 | 0.83 | air |  |
| 11 | 30.7152 | 2.39 | 1.84666 / 23.8 | element 6 |
| 12 | -24.1549 | 0.28 | air |  |
| 13 | -48.1754 | 0.8 | 1.68893 / 31.1 | element 7, asphere |
| 14 | 22.4811 | d14 | air | asphere |
| 15 | infinity | d15 | air | stop |
| 16 | 15.9258 | 2.01 | 1.497 / 81.5 | element 8, asphere |
| 17 | 624.943 | 0.1 | air | asphere |
| 18 | 20.8428 | 0.8 | 1.52249 / 59.8 | element 9 |
| 19 | 12.9042 | 5.16 | 1.43875 / 94.9 | element 10 |
| 20 | -10.4681 | 0.1 | air |  |
| 21 | 31.9817 | 0.8 | 1.83481 / 42.7 | element 11 |
| 22 | 8.6198 | 4.08 | 1.43875 / 94.9 | element 12 |
| 23 | -19.3891 | d23 | air |  |
| 24 | 149.8653 | 1.71 | 1.43875 / 94.9 | element 13 |
| 25 | -22.257 | 1.45 | 1.804 / 46.6 | element 14 |
| 26 | -33.9684 | 5 | air |  |
| 27 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 28 | infinity | 2.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | 47.4693 | -4.37295E-05 | -1.39711E-03 | 4.02366E-05 | 5.82479E-05 | 1.1672E-06 | -1.68063E-06 | -5.07769E-07 |
| 14 | -64.2254 | -3.80389E-04 | -4.66923E-04 | -2.07618E-04 | 7.98888E-05 | 4.10627E-06 | -3.38731E-06 | -1.59939E-07 |
| 16 | 5.93475 | 4.936E-04 | -6.57759E-04 | 1.07423E-04 | 1.51399E-05 | -1.33239E-05 | -2.92124E-07 | 4.36997E-07 |
| 17 | -581845 | 6.72586E-04 | 1.93061E-05 | 2.85766E-05 | 1.53356E-05 | -7.23213E-06 | 2.42589E-06 | -1.05199E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 13 | 1.32601E-07 | 3.94367E-09 | -1.09023E-09 | -2.25118E-10 | 4.35299E-12 | 3.51293E-12 | -1.40148E-13 |
| 14 | 9.53406E-08 | 1.57877E-09 | 2.82785E-10 | -2.87572E-10 | -8.16405E-12 | 4.35402E-12 | -2.17947E-13 |
| 16 | 7.8985E-08 | -3.95271E-08 | 5.27871E-09 | -6.70133E-10 | 5.544E-11 | 8.95559E-12 | -1.87711E-12 |
| 17 | 1.08339E-07 | 4.01348E-08 | -8.71853E-09 | 4.05402E-10 | -3.11007E-11 | -1.30264E-11 | 3.04202E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 13 | 3.59516E-14 | -9.44198E-16 | -1.04176E-15 | 7.76239E-17 |
| 14 | -3.03726E-14 | 4.52822E-15 | 2.05464E-15 | -2.61566E-16 |
| 16 | -1.26405E-13 | 3.92265E-14 | 4.95597E-15 | -1.01928E-15 |
| 17 | 6.03886E-13 | -5.54732E-14 | -1.87329E-14 | 1.86351E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.75 | mm | 0.011 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 6.11 | mm | 0.0244 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 9.47 | mm | 0.0379 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
