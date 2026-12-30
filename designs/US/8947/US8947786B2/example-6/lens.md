# Zoom lens, 11 elements, 2.83 to 9.78 mm, f/1.66 to 3.12

- lens: US8947786B2/example-6
- source: US8947786B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.83 to 9.78
- f_number: 1.66 to 3.12
- half_field_deg: 60.425 to 19.025
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 11 elements and 4 aspheric surfaces. The focal length is 2.83 to 9.78 mm
at f/1.66 to 3.12, with a half field of 60.425 to 19.025 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d13 | d21 |
|---|---|---|---|---|---|---|
| 1 | 2.83 | 1.66 | 60.425 | 20.33 | 10.68 | 5 |
| 2 | 6.3 | 2.19 | 29.09 | 3.36 | 6.02 | 9.66 |
| 3 | 9.78 | 3.12 | 19.025 | 1.75 | 1.35 | 14.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.503 | 5.5 | 1.7859 / 44.2 | element 1 |
| 2 | 13.33 | 3.02 | air |  |
| 3 | 18.0008 | 1.21 | 1.7859 / 44.2 | element 2 |
| 4 | 10.8276 | 2.94 | air |  |
| 5 | 18.4459 | 1.41 | 1.90366 / 31.3 | element 3 |
| 6 | 8.3087 | 3.71 | air |  |
| 7 | 50.372 | 2.42 | 1.68003 / 57.2 | element 4 |
| 8 | 14.1335 | 1.18 | air |  |
| 9 | 35.6214 | 4.23 | 1.84666 / 23.8 | element 5 |
| 10 | -24.7565 | 0.1 | air |  |
| 11 | -25.0839 | 0.8 | 1.72784 / 47.9 | element 6, asphere |
| 12 | -415.6721 | d12 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 9.1958 | 2.16 | 1.56865 / 58.3 | element 7, asphere |
| 15 | 420.7237 | 0.68 | air | asphere |
| 16 | 19.7026 | 0.8 | 1.78461 / 54.7 | element 8 |
| 17 | 9.5204 | 3.88 | 1.43875 / 94.9 | element 9 |
| 18 | -9.5965 | 0.1 | air |  |
| 19 | 30.7434 | 1.54 | 1.7894 / 35 | element 10 |
| 20 | 5.9257 | 3.74 | 1.43875 / 94.9 | element 11 |
| 21 | -60.0767 | d21 | air |  |
| 22 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 23 | infinity | 2.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0.51153 | 1.53135E-05 | -1.29918E-05 | 1.94259E-05 | 7.40611E-07 | -5.54297E-07 | 5.99262E-08 | 1.47489E-08 |
| 12 | 614.778 | 3.14953E-05 | -1.16531E-04 | 1.55138E-05 | -1.12166E-06 | 4.94743E-07 | -8.80325E-08 | -3.1169E-09 |
| 14 | 1.62093 | 2.77736E-04 | -3.70481E-04 | 6.59883E-05 | -9.43399E-06 | -2.12829E-06 | 1.2182E-07 | 3.00776E-07 |
| 15 | -340310 | 3.56285E-04 | 9.20485E-04 | -3.2879E-04 | 1.08164E-04 | -7.01381E-06 | -1.76498E-06 | -4.43984E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 11 | -2.43655E-09 | -3.38052E-10 | 3.75883E-11 | 1.24004E-11 | -4.47876E-13 | -1.48667E-13 | 1.20344E-14 |
| 12 | 3.41963E-10 | 4.31856E-11 | 1.35997E-11 | 6.03476E-12 | -3.08367E-13 | -9.66016E-14 | -1.44382E-14 |
| 14 | -4.88086E-08 | -7.6449E-09 | -1.09076E-09 | 6.67504E-10 | 5.22823E-11 | -7.65012E-12 | -3.68007E-12 |
| 15 | 7.40475E-08 | 1.12159E-08 | -2.84552E-09 | 2.08904E-10 | -1.34547E-10 | 3.97671E-12 | 3.08415E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 11 | -6.53848E-15 | 1.04376E-15 | -1.23871E-17 | -3.20724E-18 |
| 12 | 1.17954E-15 | 1.04623E-16 | 4.05854E-17 | -4.27019E-18 |
| 14 | -3.71267E-13 | 5.11984E-14 | 4.47149E-14 | -5.79184E-15 |
| 15 | 3.04669E-13 | -3.29915E-15 | -2.01036E-14 | 1.27668E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.83 | mm | 0.0113 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 6.3 | mm | 0.0252 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 9.78 | mm | 0.0391 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
