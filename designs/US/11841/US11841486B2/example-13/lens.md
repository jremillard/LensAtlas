# Camera lens, 15 elements, 32.024 mm, f/1.03

- lens: US11841486B2/example-13
- source: US11841486B2
- example: Example 13, TABLE-US-00046 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.024
- f_number: 1.03
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
15 elements and 2 aspheric surfaces. The focal length is 32.024 mm at f/1.03, with a half field of
24.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -80.28635 | 2 | 1.48749 / 70.24 | element 1 |
| 2 | 42.98733 | 13 | air |  |
| 3 | -63.79046 | 1.86 | 1.62004 / 36.26 | element 2 |
| 4 | 51.39741 | 12.441 | 1.88299 / 40.78 | element 3 |
| 5 | -144.73231 | 0.1 | air |  |
| 6 | 176.27919 | 7.877 | 2.00069 / 25.46 | element 4 |
| 7 | -160.05852 | 0.1 | air |  |
| 8 | 24017.51177 | 11.145 | 1.497 / 81.54 | element 5 |
| 9 | -53.46758 | 2.02 | 1.95906 / 17.47 | element 6 |
| 10 | -141.7615 | 0.1 | air |  |
| 11 | 73.80784 | 6.228 | 1.43875 / 94.66 | element 7 |
| 12 | -6705.69476 | 0.1 | air |  |
| 13 | 135.56611 | 4.2 | 1.497 / 81.54 | element 8 |
| 14 | 188.15073 | 5.524 | air |  |
| 15 | 48.95259 | 5.513 | 1.95906 / 17.47 | element 9 |
| 16 | 205.45635 | 0.253 | air |  |
| 17 | 25.65935 | 8.918 | 1.59282 / 68.62 | element 10 |
| 18 | -442.23226 | 1.2 | 1.80809 / 22.76 | element 11 |
| 19 | 17.92257 | 5.504 | air |  |
| 20 | infinity | 5 | air | stop |
| 21 | -17.88285 | 1.5 | 1.68948 / 31.02 | element 12, asphere |
| 22 | -49.72259 | 0.5 | air | asphere |
| 23 | 213.0272 | 6.649 | 1.816 / 46.62 | element 13 |
| 24 | -19.33525 | 1.12 | 1.62004 / 36.26 | element 14 |
| 25 | 47.67656 | 6.689 | 1.88299 / 40.78 | element 15 |
| 26 | -31.38846 | 14.098 | air |  |
| 27 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 21 | 0 | 1.7715606E-04 | 1.7074166E-05 | -5.3189612E-06 | -1.7052372E-07 | 1.0629596E-07 | 3.7804819E-10 | -1.7627478E-09 |
| 22 | 0 | 1.7642986E-04 | 1.6476812E-05 | -4.6629565E-06 | -2.6282483E-07 | 1.1534278E-07 | -2.9531996E-10 | -1.9368547E-09 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 21 | 3.7456752E-11 | 2.1780336E-11 | -1.0619291E-12 | -1.6070128E-13 | 1.2952078E-14 | 4.9200989E-16 | -7.4222889E-17 |
| 22 | 8.2583641E-11 | 1.9811305E-11 | -1.3990529E-12 | -1.1461723E-13 | 1.1207794E-14 | 2.9951674E-16 | -4.5040584E-17 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 21 | 6.6519028E-19 | 1.6312319E-19 | -5.4198359E-21 |
| 22 | 5.5182976E-20 | 7.2914615E-20 | -1.3034388E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.024 | mm | 0.128 | printed | TABLE-US-00046 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
