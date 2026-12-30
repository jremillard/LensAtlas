# Miniature camera lens, 5 elements, 4.172 mm, f/1.71

- lens: US8908289B2/example-1
- source: US8908289B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.172
- f_number: 1.71
- half_field_deg: 28.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 4.172 mm at
f/1.71, with a half field of 28.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.1962 | 0.5 | 1.9 / 23.9 | element 1, asphere |
| 2 | -25.9839 | 0.2 | air | asphere |
| 3 | 1.7653 | 1.117 | 1.4714 / 76.6 | element 2, asphere |
| 4 | 245.3966 | 0.213 | air | asphere |
| 5 | infinity | 0.484 | air | stop |
| 6 | -1.9706 | 0.655 | 1.6318 / 23.2 | element 3, asphere |
| 7 | -3.1984 | 0.403 | air | asphere |
| 8 | 1.4948 | 0.491 | 1.5311 / 55.4 | element 4, asphere |
| 9 | 1.6045 | 0.55 | air | asphere |
| 10 | 2.2618 | 0.495 | 1.5311 / 55.4 | element 5, asphere |
| 11 | 1.7908 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.234 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.8178918 | 0 | 3.314457E-03 | 0 | -9.0478E-04 | 0 | 1.107746E-04 | 0 |
| 2 | -1.00843342 | 0 | 3.015546E-03 | 0 | -5.559998E-04 | 0 | 7.066883E-05 | 0 |
| 3 | -0.1951005 | -9.325674E-03 | 1.178508E-02 | -1.226436E-02 | 2.876158E-04 | 2.804896E-03 | -1.167997E-02 | 6.5149E-04 |
| 4 | -19.51941 | -1.373735E-02 | 6.281687E-03 | -1.939076E-02 | -6.412338E-03 | 1.029328E-03 | 1.997997E-03 | 4.541919E-04 |
| 6 | -0.92339824 | 0 | -5.062983E-02 | 0 | 4.28416E-02 | 0 | -1.508137E-02 | 0 |
| 7 | -1.08183783 | 0 | -1.102399E-01 | 0 | 1.502402E-01 | 0 | -1.091055E-01 | 0 |
| 8 | -0.6859939 | 0 | -1.56329E-01 | 0 | 5.221782E-02 | 0 | -1.725711E-02 | 0 |
| 9 | -0.98896131 | 0 | -8.846079E-02 | 0 | 1.033236E-02 | 0 | 9.920572E-04 | 0 |
| 10 | -13.72081 | 0 | -3.554031E-02 | 0 | 8.590415E-03 | 0 | 6.183899E-04 | 0 |
| 11 | -9.008005 | 0 | -2.285202E-02 | 0 | -1.330516E-03 | 0 | 1.93455E-03 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -3.631103E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -4.457105E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.567743E-02 | -8.306755E-04 | -1.099378E-02 | -6.678945E-05 | 3.663655E-03 | 1.973703E-04 | -7.234609E-04 |
| 4 | -1.199506E-03 | 8.648156E-04 | -1.286812E-04 | -1.313256E-03 | -1.276691E-03 | 1.366674E-03 | 0 |
| 6 | 1.188782E-02 | 0 | 3.288304E-03 | 0 | 2.695346E-03 | 0 | -6.851868E-03 |
| 7 | 7.0111E-02 | 0 | -2.471289E-02 | 0 | 7.049701E-03 | 0 | -1.628896E-03 |
| 8 | 3.001579E-03 | 0 | -9.451758E-06 | 0 | -9.238682E-05 | 0 | 8.801745E-06 |
| 9 | -3.905443E-04 | 0 | -4.424448E-04 | 0 | 1.715627E-04 | 0 | -2.032264E-05 |
| 10 | -3.441543E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -2.240361E-04 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.172 | mm | 0.0167 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
