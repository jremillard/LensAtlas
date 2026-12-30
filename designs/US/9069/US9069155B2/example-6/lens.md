# Zoom lens, 14 elements, 4.71 to 96.57 mm, f/1.66 to 3.13

- lens: US9069155B2/example-6
- source: US9069155B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.71 to 96.57
- f_number: 1.66 to 3.13
- half_field_deg: 33 to 1.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and image pickup apparatus". It has
14 elements and 6 aspheric surfaces. The focal length is 4.71 to 96.57 mm at f/1.66 to 3.13, with a
half field of 33 to 1.75 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 4.71 | 1.66 | 33 | 0.85 | 21.93 | 6.99 | 8.61 |
| 2 | 96.57 | 3.13 | 1.75 | 21.68 | 1.1 | 13.08 | 2.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.7973 | 1.4 | 1.92286 / 18.9 | element 1 |
| 2 | 27.9104 | 6.01 | 1.497 / 81.5 | element 2 |
| 3 | 185.1326 | 0.1 | air |  |
| 4 | 31.7767 | 3.65 | 1.713 / 53.9 | element 3 |
| 5 | 82.3261 | 0.1 | air |  |
| 6 | 33.138 | 3 | 1.79952 / 42.2 | element 4 |
| 7 | 66.6688 | d7 | air |  |
| 8 | 65.2429 | 0.7 | 1.90366 / 31.3 | element 5 |
| 9 | 6.2538 | 3.4 | air |  |
| 10 | -31.9124 | 0.69 | 1.883 / 40.8 | element 6 |
| 11 | 9.4922 | 3.7 | 1.92286 / 18.9 | element 7 |
| 12 | -45.4778 | 0.3 | air |  |
| 13 | 32.4273 | 0.9 | 1.56865 / 58.6 | element 8, asphere |
| 14 | 14.8889 | d14 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 8.6327 | 3.6 | 1.80348 / 40.5 | element 9, asphere |
| 17 | -292.7038 | 0.1 | air | asphere |
| 18 | 45.3427 | 0.64 | 1.834 / 37.3 | element 10 |
| 19 | 7.6903 | d19 | air |  |
| 20 | 13.6961 | 4 | 1.497 / 81.5 | element 11 |
| 21 | -13.6403 | 0.4 | air |  |
| 22 | -12.1875 | 0.73 | 1.92286 / 18.9 | element 12 |
| 23 | -57.6674 | 0.1 | air |  |
| 24 | 157.4965 | 2.6 | 1.83481 / 42.7 | element 13 |
| 25 | -19.4587 | 0.1 | air |  |
| 26 | 65.3361 | 1.5 | 1.50957 / 56.4 | element 14, asphere |
| 27 | -56.1034 | d27 | air | asphere |
| 28 | infinity | 1.61 | 1.5168 / 64.2 |  |
| 29 | infinity | 1.36 | air |  |
| 30 | infinity | 0.32 | 1.5168 / 64.2 |  |
| 31 | infinity | 1.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0.0296041 | -4.4770881E-03 | 4.1896391E-05 | 2.6392101E-05 | 3.9707003E-06 | -1.0550434E-07 | -1.9904776E-07 | -2.8799774E-08 |
| 14 | -0.0072175 | -4.8457145E-03 | 3.5878877E-05 | 1.4187558E-06 | -6.9808134E-07 | 5.4783897E-08 | -1.5365775E-08 | -2.4574665E-08 |
| 16 | -0.2708769 | 2.1082226E-04 | -7.7901859E-05 | -1.6982741E-06 | 2.3020999E-06 | 7.6338633E-08 | -5.8937336E-08 | -1.1121252E-08 |
| 17 | 0.0222643 | 6.6863847E-04 | -1.3944848E-04 | 1.8358496E-05 | 2.9022377E-06 | -8.1237667E-08 | -1.1071405E-07 | -1.3910687E-08 |
| 26 | -0.0029347 | -6.3083461E-05 | -1.995286E-04 | -1.0490868E-05 | 9.2735485E-08 | -2.5789168E-07 | -1.2703565E-07 | -2.219092E-08 |
| 27 | -0.0008404 | -5.4110995E-04 | 2.9639209E-05 | -1.4955662E-05 | -3.8451971E-06 | -5.1700888E-07 | -1.8886983E-08 | 3.0383883E-09 |

| surface | A10 |
|---|---|
| 13 | 6.5044296E-09 |
| 14 | 2.6124469E-09 |
| 16 | 1.7767059E-09 |
| 17 | 3.2297493E-09 |
| 26 | 5.2989623E-09 |
| 27 | 1.5793514E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.71 | mm | 0.0188 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 96.57 | mm | 0.386 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
