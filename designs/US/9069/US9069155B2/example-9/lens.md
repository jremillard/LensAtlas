# Zoom lens, 14 elements, 4.7 to 96.41 mm, f/1.68 to 3.15

- lens: US9069155B2/example-9
- source: US9069155B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.7 to 96.41
- f_number: 1.68 to 3.15
- half_field_deg: 33.3 to 1.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and image pickup apparatus". It has
14 elements and 4 aspheric surfaces. The focal length is 4.7 to 96.41 mm at f/1.68 to 3.15, with a
half field of 33.3 to 1.75 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 1.68 | 33.3 | 0.85 | 23.65 | 9 | 6.01 |
| 2 | 96.41 | 3.15 | 1.75 | 23.4 | 1.1 | 12.54 | 2.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.7867 | 1.4 | 1.92286 / 20.9 | element 1 |
| 2 | 29.467 | 5.81 | 1.497 / 81.5 | element 2 |
| 3 | 129.8106 | 0.1 | air |  |
| 4 | 34.9285 | 3.65 | 1.713 / 53.9 | element 3 |
| 5 | 98.15 | 0.1 | air |  |
| 6 | 29.5623 | 3.2 | 1.713 / 53.9 | element 4 |
| 7 | 65.3686 | d7 | air |  |
| 8 | 63.0691 | 0.7 | 1.90366 / 31.3 | element 5 |
| 9 | 5.309 | 3.5 | air |  |
| 10 | -23.3657 | 0.69 | 1.883 / 40.8 | element 6 |
| 11 | 17.0091 | 2.7 | 1.92286 / 18.9 | element 7 |
| 12 | -19.9463 | 0.3 | air |  |
| 13 | 28.2842 | 0.9 | 1.56865 / 58.6 | element 8, asphere |
| 14 | 12.3094 | d14 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 10.6177 | 3.5 | 1.80348 / 40.5 | element 9, asphere |
| 17 | 428.2183 | 0.1 | air | asphere |
| 18 | 10.6114 | 0.64 | 1.92286 / 20.9 | element 10 |
| 19 | 7.2554 | d19 | air |  |
| 20 | 17.787 | 3.2 | 1.497 / 81.5 | element 11 |
| 21 | -13.8569 | 0.4 | air |  |
| 22 | -12.1875 | 0.73 | 1.92286 / 18.9 | element 12 |
| 23 | -33.7746 | 2.26 | 1.618 / 63.3 | element 13 |
| 24 | -16.2957 | 0.1 | air |  |
| 25 | 66.6844 | 2 | 1.83481 / 42.7 | element 14 |
| 26 | -153.327 | d26 | air |  |
| 27 | infinity | 1.61 | 1.5168 / 64.2 |  |
| 28 | infinity | 1.36 | air |  |
| 29 | infinity | 0.32 | 1.5168 / 64.2 |  |
| 30 | infinity | 1.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0.0560328 | -4.1149921E-03 | 1.8364647E-04 | 3.3503119E-05 | 4.4975056E-06 | 1.2544831E-07 | -1.0879249E-07 | -8.387959E-10 |
| 14 | -0.039348 | -4.5513577E-03 | 2.3781035E-05 | 3.8009681E-06 | -3.6405227E-07 | 9.7489572E-08 | 1.7253586E-08 | -4.3923973E-09 |
| 16 | -0.223498 | 3.791685E-04 | -8.5206069E-05 | 9.1300765E-08 | 2.3018321E-06 | 7.1102863E-08 | -4.234869E-08 | -7.1522756E-09 |
| 17 | 0.022419 | 6.2635247E-04 | -9.9135204E-05 | 1.5749726E-05 | 2.1862782E-06 | -9.3532266E-08 | -6.9161162E-08 | -6.0886899E-10 |

| surface | A10 |
|---|---|
| 13 | 1.4268776E-08 |
| 14 | 1.1433957E-08 |
| 16 | 1.2391463E-09 |
| 17 | 1.0226063E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 96.41 | mm | 0.386 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
