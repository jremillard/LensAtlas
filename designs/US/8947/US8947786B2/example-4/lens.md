# Zoom lens, 10 elements, 2.84 to 7.82 mm, f/1.46 to 2.55

- lens: US8947786B2/example-4
- source: US8947786B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.84 to 7.82
- f_number: 1.46 to 2.55
- half_field_deg: 54.895 to 21.625
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 4 aspheric surfaces. The focal length is 2.84 to 7.82 mm
at f/1.46 to 2.55, with a half field of 54.895 to 21.625 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d11 | d19 |
|---|---|---|---|---|---|---|
| 1 | 2.84 | 1.46 | 54.895 | 11.85 | 8.26 | 5 |
| 2 | 5.33 | 1.84 | 31.275 | 2.74 | 4.79 | 8.47 |
| 3 | 7.82 | 2.55 | 21.625 | 1.63 | 1.33 | 11.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.7189 | 4 | 1.7725 / 49.6 | element 1 |
| 2 | 11.4766 | 3.15 | air |  |
| 3 | 17.941 | 4 | 1.83481 / 42.7 | element 2 |
| 4 | 7.0699 | 2.91 | air |  |
| 5 | 23.5228 | 1.22 | 1.83481 / 42.7 | element 3 |
| 6 | 7.876 | 2.18 | air |  |
| 7 | 27.8831 | 2.28 | 1.84666 / 23.8 | element 4 |
| 8 | -19.4582 | 0.24 | air |  |
| 9 | -22.9241 | 1.43 | 1.80001 / 42.6 | element 5, asphere |
| 10 | 108.7352 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 9.4956 | 2.3 | 1.56865 / 58.3 | element 6, asphere |
| 13 | 433.312 | 0.1 | air | asphere |
| 14 | 19.2161 | 0.8 | 1.72916 / 54.7 | element 7 |
| 15 | 7.7958 | 4.5 | 1.497 / 81.5 | element 8 |
| 16 | -9.2217 | 0.1 | air |  |
| 17 | 25.4943 | 0.8 | 1.801 / 35 | element 9 |
| 18 | 5.581 | 3.61 | 1.497 / 81.5 | element 10 |
| 19 | -32.3197 | d19 | air |  |
| 20 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 21 | infinity | 1.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | -4.87656 | -8.03212E-04 | 1.49916E-04 | 2.60125E-05 | 2.92345E-06 | -1.18684E-06 | 5.99945E-08 | 2.21698E-08 |
| 10 | -67.8381 | -7.1752E-04 | 2.47294E-05 | 9.61191E-06 | -3.82686E-07 | -8.13841E-09 | -1.30558E-10 | 5.21048E-12 |
| 12 | 1.09986 | 1.84801E-04 | -4.56479E-04 | 5.86107E-05 | -3.8372E-06 | -3.26237E-06 | -1.02756E-06 | 5.12768E-07 |
| 13 | -359483 | 2.72193E-04 | 7.707E-04 | -3.16217E-04 | 1.08414E-04 | -1.05165E-05 | -2.30534E-06 | 7.23979E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 9 | -1.29634E-09 | 1.16419E-09 | 6.91799E-12 | -2.67109E-11 | -4.4857E-12 | -5.6275E-13 | 3.31303E-14 |
| 10 | 1.16805E-14 | 1.50561E-15 | 9.84807E-17 | 4.21223E-18 | 1.29363E-19 | 4.46466E-21 | 1.88547E-22 |
| 12 | -5.8194E-08 | -8.66467E-09 | -7.26616E-10 | 6.94879E-10 | 2.63256E-11 | -1.02624E-11 | -3.74689E-12 |
| 13 | 8.12579E-08 | 9.32165E-09 | -3.59107E-09 | 1.36437E-10 | -1.27259E-10 | 7.96313E-12 | 3.4797E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 9 | 3.4694E-14 | 6.38557E-15 | 2.6785E-16 | -2.3587E-16 |
| 10 | 8.57691E-25 | 3.45069E-25 | 1.86092E-26 | 6.63338E-28 |
| 12 | -3.15781E-13 | 6.99035E-14 | 4.5848E-14 | -6.05001E-15 |
| 13 | 3.26319E-13 | -3.79536E-14 | -2.23374E-14 | 2.19562E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.84 | mm | 0.0114 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 5.33 | mm | 0.0213 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 7.82 | mm | 0.0313 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
