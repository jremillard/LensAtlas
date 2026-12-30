# Camera lens, 11 elements, 46.345 mm, f/2.88

- lens: US10591702B2/example-4
- source: US10591702B2
- example: Example 4, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.345
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 46.345 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 416.72917 | 1.7 | 1.56732 / 42.82 | element 1 |
| 2 | 24.64555 | 4.906 | air |  |
| 3 | 65.14562 | 1.5 | 1.497 / 81.61 | element 2 |
| 4 | 30.43479 | 2.623 | air |  |
| 5 | 33.15394 | 4.145 | 1.83481 / 42.72 | element 3 |
| 6 | 72.56619 | 7.322 | air |  |
| 7 | 26.68456 | 6.805 | 1.6516 / 58.55 | element 4 |
| 8 | -109.33191 | 3.276 | air |  |
| 9 | -94.02283 | 8.15 | 1.497 / 81.61 | element 5 |
| 10 | -15.60925 | 1.01 | 1.51742 / 52.43 | element 6 |
| 11 | -110.21512 | 4.586 | air |  |
| 12 | infinity | 9.092 | air | stop |
| 13 | -14.41805 | 1.1 | 1.69895 / 30.13 | element 7 |
| 14 | 192.33358 | 5.869 | 1.497 / 81.61 | element 8 |
| 15 | -24.81493 | 0.15 | air |  |
| 16 | 135.38687 | 8.5 | 1.854 / 40.38 | element 9, asphere |
| 17 | -29.82799 | 3.151 | air | asphere |
| 18 | -42.37296 | 3.064 | 1.85026 / 32.27 | element 10 |
| 19 | -32.31055 | 1.51 | 1.58144 / 40.75 | element 11 |
| 20 | -351.5013 | 25 | air |  |
| 21 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 22 | infinity | 3.526 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 16 | -1 | 1.7489866E-06 | -8.7233527E-07 | 7.0254484E-08 | 5.3294379E-10 | -2.881537E-10 | 9.5432233E-12 | 1.6172816E-13 |
| 17 | -1 | 1.0380844E-05 | -1.5845984E-06 | 2.098965E-07 | -9.9900471E-09 | -4.5119082E-10 | 7.101075E-11 | -1.5827675E-12 |

| surface | A11 | A12 |
|---|---|---|
| 16 | -1.4351072E-14 | 4.4781065E-16 |
| 17 | -9.7109551E-14 | 3.9948097E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.345 | mm | 0.185 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
